import assert from "node:assert/strict";
import { test } from "node:test";
import { Watch } from "../ui/watch.js";

test("it measures what passes between the clicks", () => {
  const one = new Watch();
  one.start(1000); one.start(1500);
  assert.equal(one.long(4000), 3000);
  one.stop(5000); one.stop(9000);
  assert.equal(one.long(99999), 4000);
  one.toggle(10000); one.toggle(10250);
  assert.equal(one.long(0), 4250);
  one.reset();
  assert.deepEqual([one.long(5), one.running, one.used], [0, false, false]);
});
test("laps", () => {
  const one = new Watch();
  one.lap(10);
  assert.equal(one.laps.length, 0);
  one.start(0);
  for (const at of [1200, 2100, 2100, 4000]) one.lap(at);
  assert.deepEqual(one.laps, [{ long: 1200, all: 1200 }, { long: 900, all: 2100 }, { long: 1900, all: 4000 }]);
  assert.deepEqual(one.ends(), [1, 2]);
  one.stop(4100); one.lap(4200);
  assert.equal(one.laps.length, 3);
});
