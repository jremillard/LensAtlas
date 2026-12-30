# Miniature camera lens, 6 elements

- lens: US11360285B2/table-5
- source: US11360285B2
- example: Table 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.224
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and camera module". It has 6 elements and 8 aspheric surfaces. The focal length is 1.224 mm.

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
| 1 | 13.238 | 0.697 | 1.7725 / 49.62 | element 1 |
| 2 | 2.934 | 1.903 | air |  |
| 3 | -9.241 | 0.5 | 1.5348 / 55.71 | element 2, asphere |
| 4 | 2.518 | 0.334 | air | asphere |
| 5 | 3.128 | 2.577 | 1.6612 / 20.35 | element 3, asphere |
| 6 | 4 | 0.606 | air | asphere |
| 7 | infinity | 0.032 | air | stop |
| 8 | -8.552 | 1.523 | 1.7725 / 49.62 | element 4 |
| 9 | -2.347 | 0.1 | air |  |
| 10 | 5.745 | 2.088 | 1.5311 / 55.91 | element 5, asphere |
| 11 | -1.826 | 0.113 | air | asphere |
| 12 | -1.761 | 0.927 | 1.6612 / 20.35 | element 6, asphere |
| 13 | -2.854 | 0.1 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 15 | infinity | 2.105 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.2248E-02 | -5.073E-03 | 5.39E-04 | -2.2E-05 | 0 |
| 4 | 0 | 1.5053E-02 | 8.656E-03 | 8.486E-03 | -4.581E-03 | 5.34E-04 |
| 5 | 0 | 5.118E-03 | 1.6724E-02 | -1.87E-03 | -2.67E-04 | 0 |
| 6 | 0 | 5.904E-02 | 2.7168E-02 | 0 | 0 | 0 |
| 10 | 0 | -3.894E-03 | 3.384E-03 | -2.718E-03 | 6.83E-04 | 0 |
| 11 | 0 | -2.7791E-02 | 4.9663E-02 | -2.0176E-02 | 3.89E-03 | 0 |
| 12 | 0 | -3.688E-03 | 5.1273E-02 | -2.4811E-02 | 5.314E-03 | 0 |
| 13 | 0 | 2.9963E-02 | 1.522E-03 | -1.976E-03 | 3.38E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 2.105 | mm | 0.024 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 1.224 | mm | 0.0049 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.224 mm follows from the table.
