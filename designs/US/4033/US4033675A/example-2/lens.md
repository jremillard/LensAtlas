# Wide-angle lens for large-format cameras

- lens: US4033675A/example-2
- source: US4033675A
- example: Example II
- type: wide-angle lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 4.5
- half_field_deg: 50.0
- wavelength_um: 0.5876
- reading: AI

## Description

Two negative menisci in front, a cemented triplet, the stop, a cemented doublet and a small negative
meniscus behind. The small last group leaves room to tilt and shift the lens in a view camera.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 2.335 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1248 | 2.67 | 1.54072 / 47.2 |  |
| 2 | 128.667 | 0.93 | air |  |
| 3 | 46.533 | 2 | 1.61266 / 44.3 |  |
| 4 | 28.853 | 24.8 | air |  |
| 5 | 35.067 | 18.67 | 1.79877 / 44.27 |  |
| 6 | -45.528 | 1.4 | 1.67163 / 38.8 |  |
| 7 | 39.6 | 4.4 | 1.51823 / 59.0 |  |
| 8 | 419.6 | 4.67 | air |  |
| 9 | -186.67 | 8 | 1.48749 / 70.0 |  |
| 10 | -18.133 | 14.13 | 1.60342 / 38.0 |  |
| 11 | -40.533 | 8.67 | air |  |
| 12 | -21.387 | 2.13 | 1.60311 / 60.7 |  |
| 13 | -42.363 | 66.49 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| bf | back focal length |  | 66.49 | mm | 0.266 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints the radius of surface 2 as 128.667, claim 9 as 128.677. The difference has no
  visible effect; the table is used here.
- The table prints "8 0.93" for the space behind surface 2; claim 9 has 0.93.
- Stop: the text puts it between the third and the fourth lens group and prints no distance.
- Field: the table prints the full angle of 100°.
- The table was read by an AI from the text of the patent and traced before it was taken.
