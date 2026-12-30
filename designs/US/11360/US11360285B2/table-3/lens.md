# Miniature camera lens, 6 elements

- lens: US11360285B2/table-3
- source: US11360285B2
- example: Table 3, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.703
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and camera module". It has 6 elements and 10 aspheric surfaces. The focal length is 1.703 mm.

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
| 1 | 14.12 | 0.622 | 1.7725 / 49.62 | element 1 |
| 2 | 3.132 | 1.253 | air |  |
| 3 | 23.154 | 0.694 | 1.5311 / 55.91 | element 2, asphere |
| 4 | 2.16 | 0.698 | air | asphere |
| 5 | 3.684 | 2.8 | 1.6612 / 20.35 | element 3, asphere |
| 6 | 5.601 | 0.319 | air | asphere |
| 7 | infinity | 0.177 | air | stop |
| 8 | 58.845 | 2.091 | 1.618 / 63.39 | element 4, asphere |
| 9 | -2.654 | 0.1 | air | asphere |
| 10 | 4.258 | 2.631 | 1.5348 / 55.71 | element 5, asphere |
| 11 | -2.417 | 0.043 | air | asphere |
| 12 | -2.399 | 1.368 | 1.6328 / 23.3 | element 6, asphere |
| 13 | -8.176 | 0.5 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 15 | infinity | 1.312 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.8077E-02 | -9.05E-03 | 9.06E-04 | -3.5E-05 |
| 4 | 0 | 3.6319E-02 | 7.743E-03 | -1.13E-02 | 2.216E-03 |
| 5 | 0 | 1.981E-03 | 7.313E-03 | -3.87E-03 | 5.06E-04 |
| 6 | 0 | 3.6503E-02 | 5.721E-03 | 0 | 0 |
| 8 | 0 | 2.0138E-02 | 2.55E-04 | 0 | 0 |
| 9 | 0 | 3.421E-03 | -1.3E-04 | -8.1E-04 | 2.16E-04 |
| 10 | 0 | 1.956E-03 | -2.24E-03 | 4.58E-04 | -8.1E-05 |
| 11 | 0 | -1.927E-02 | 2.0429E-02 | -4.99E-03 | 4.78E-04 |
| 12 | 0 | -8.59E-03 | 1.4604E-02 | -3.9E-03 | 4.34E-04 |
| 13 | 0 | 2.3554E-02 | -5.1E-03 | 4.95E-04 | -2.2E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 1.312 | mm | 0.034 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 1.703 | mm | 0.00681 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.703 mm follows from the table.
