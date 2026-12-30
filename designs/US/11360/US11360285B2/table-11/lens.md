# Miniature camera lens, 6 elements

- lens: US11360285B2/table-11
- source: US11360285B2
- example: Table 11, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.173
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and camera module". It has 6 elements and 8 aspheric surfaces. The focal length is 1.173 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.698 | 0.75 | 1.7725 / 49.62 | element 1 |
| 2 | 3.293 | 2.243 | air |  |
| 3 | -6.743 | 0.778 | 1.5348 / 55.71 | element 2, asphere |
| 4 | 1.887 | 1.078 | air | asphere |
| 5 | 4.235 | 1.726 | 1.6612 / 20.35 | element 3, asphere |
| 6 | -21.574 | 0.847 | air | asphere |
| 7 | infinity | 0 | air | stop |
| 8 | 6.955 | 1.417 | 1.5348 / 55.71 | element 4, asphere |
| 9 | -1.497 | 0.1 | air | asphere |
| 10 | -2.466 | 0.5 | 1.6612 / 20.35 | element 5, asphere |
| 11 | 8.001 | 0.1 | air | asphere |
| 12 | 5.972 | 1.653 | 1.7725 / 49.62 | element 6 |
| 13 | -3.506 | 0.1 | air |  |
| 14 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 15 | infinity | 2.312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.5434E-02 | -2.116E-03 | 1.5E-04 | -4E-06 |
| 4 | 0 | 1.2125E-02 | 3.874E-03 | 2.595E-03 | -9.85E-04 |
| 5 | 0 | 1.0111E-02 | 8.928E-03 | -1.295E-03 | 1.02E-04 |
| 6 | 0 | 2.7193E-02 | 5.965E-03 | 0 | 0 |
| 8 | 0 | 1.671E-03 | -3.033E-02 | 2.7011E-02 | -3.4769E-02 |
| 9 | 0 | 8.4583E-02 | -7.7767E-02 | 4.1918E-02 | -1.1029E-02 |
| 10 | 0 | 6.687E-02 | -7.4507E-02 | 3.0336E-02 | -6.024E-03 |
| 11 | 0 | 3.1499E-02 | -1.1608E-02 | 3.965E-03 | -6.2E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 2.312 | mm | 0.023 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 1.173 | mm | 0.00469 | printed | Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.173 mm follows from the table.
