# Camera lens, 5 elements

- lens: US10295800B2/table-1
- source: US10295800B2
- example: Table 1, in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by ABILITY ENTERPRISE CO., LTD. from the patent "Optical lens". It has 5 elements and
2 aspheric surfaces. The patent prints no focal length; the table gives 2.137 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.272 behind surface 4, the middle of the space.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.247 | 1.2 | 1.73 / 54.7 | element 1 |
| 2 | 2.1033 | 1.1 | air |  |
| 3 | 3.3522 | 1.608 | 1.63 / 23.4 | element 2, asphere |
| 4 | 2.4726 | 0.544 | air | asphere |
| 5 | infinity | 0.1 | air |  |
| 6 | 11.3807 | 3.975 | 1.88 / 40.8 | element 3 |
| 7 | -3.5974 | 0.08 | air |  |
| 8 | 5.9336 | 1.57 | 1.76 / 52.3 | element 4 |
| 9 | -3.4956 | 0 | air |  |
| 10 | -3.4956 | 1.067 | 2 / 19.3 | element 5 |
| 11 | -25.965 | 0.5 | air |  |
| 12 | infinity | 0.01 | air |  |
| 13 | infinity | 0.3 | 1.52 / 64.2 |  |
| 14 | infinity | 2 | air |  |
| 15 | infinity | 0.4 | 1.52 / 64.2 |  |
| 16 | infinity | 0.045 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -2.6192748E-04 | 7.1600248E-05 | -3.1777018E-05 | -4.3788E-05 |
| 4 | 0 | 9.0668609E-03 | 1.2372975E-04 | -1.4888306E-03 | 7.33564E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 0.045 | mm | 0.043 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 2.137 mm follows from the table.
