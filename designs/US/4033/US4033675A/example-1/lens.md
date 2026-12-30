# Wide-angle lens for large-format cameras

- lens: US4033675A/example-1
- source: US4033675A
- example: Example I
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
- Stop: 1.945 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 896.667 | 2.11 | 1.51118 / 50.9 |  |
| 2 | 109 | 0.11 | air |  |
| 3 | 42.889 | 1.67 | 1.61266 / 44.3 |  |
| 4 | 27.549 | 23.67 | air |  |
| 5 | 34.1 | 16.39 | 1.79877 / 44.27 |  |
| 6 | -44.444 | 2.67 | 1.67163 / 38.8 |  |
| 7 | 36.167 | 4 | 1.51823 / 59.0 |  |
| 8 | 323.889 | 3.89 | air |  |
| 9 | -181.111 | 9.67 | 1.48749 / 70.0 |  |
| 10 | -17.811 | 13.06 | 1.60342 / 38.0 |  |
| 11 | -37.044 | 7.67 | air |  |
| 12 | -20.944 | 1.67 | 1.60311 / 60.7 |  |
| 13 | -42.976 | 68.44 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | table header |
| bf | back focal length |  | 68.44 | mm | 0.274 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts it between the third and the fourth lens group and prints no distance.
- Field: the table prints the full angle of 100°.
- The table was read by an AI from the text of the patent and traced before it was taken.
