# Miniature camera lens, 6 elements

- lens: US11360285B2/table-9
- source: US11360285B2
- example: Table 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.208
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and camera module". It has 6 elements and 8 aspheric surfaces. The focal length is 1.208 mm.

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
| 1 | 11.4 | 0.758 | 1.7725 / 49.62 | element 1 |
| 2 | 3.123 | 2.154 | air |  |
| 3 | -8.038 | 0.84 | 1.5348 / 55.71 | element 2, asphere |
| 4 | 2.105 | 0.295 | air | asphere |
| 5 | 2.924 | 2.2 | 1.6612 / 20.35 | element 3, asphere |
| 6 | 3.972 | 0.841 | air | asphere |
| 7 | infinity | 0.102 | air | stop |
| 8 | 5.05 | 1.5 | 1.5348 / 55.71 | element 4, asphere |
| 9 | -4.111 | 0.1 | air | asphere |
| 10 | 5.503 | 1.486 | 1.7725 / 49.62 | element 5 |
| 11 | -2.338 | 0.121 | air |  |
| 12 | -1.996 | 1 | 1.6612 / 20.35 | element 6, asphere |
| 13 | -4.237 | 0.1 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 15 | infinity | 2.105 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.072E-03 | -4.79E-04 | 1E-05 | 0 |
| 4 | 0 | 2.8431E-02 | 3.074E-03 | 1.761E-03 | -1.496E-03 |
| 5 | 0 | 4.1547E-02 | 1.255E-03 | 3.2E-04 | -3.36E-04 |
| 6 | 0 | 9.0281E-02 | 1.4834E-02 | 0 | 0 |
| 8 | 0 | 5.0162E-02 | 8.309E-03 | -7.891E-03 | 0 |
| 9 | 0 | 2.4197E-02 | 1.5536E-02 | -7.49E-03 | 4.248E-03 |
| 12 | 0 | 3.3415E-02 | -6.158E-03 | -2.173E-03 | 6.03E-04 |
| 13 | 0 | 3.6963E-02 | -5.087E-03 | -1.664E-03 | 2.79E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 2.105 | mm | 0.024 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 1.208 | mm | 0.00483 | printed | Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.207 mm follows from the table.
