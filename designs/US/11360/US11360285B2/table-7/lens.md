# Miniature camera lens, 6 elements

- lens: US11360285B2/table-7
- source: US11360285B2
- example: Table 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.169
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system and camera module". It has 6 elements and 8 aspheric surfaces. The focal length is 1.169 mm.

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
| 1 | 9.605 | 0.853 | 1.7725 / 49.62 | element 1 |
| 2 | 2.874 | 1.661 | air |  |
| 3 | -16.267 | 0.424 | 1.5348 / 55.71 | element 2, asphere |
| 4 | 1.914 | 1.271 | air | asphere |
| 5 | -8.071 | 2.2 | 1.6142 / 25.59 | element 3, asphere |
| 6 | -2.897 | 1.1 | air | asphere |
| 7 | infinity | 0.458 | air | stop |
| 8 | 3.808 | 1.31 | 1.5286 / 76.97 | element 4 |
| 9 | -2.686 | 0.202 | air |  |
| 10 | -5.319 | 0.4 | 1.6612 / 20.35 | element 5, asphere |
| 11 | 3.092 | 0.158 | air | asphere |
| 12 | 2.786 | 1.363 | 1.5348 / 55.71 | element 6, asphere |
| 13 | -3.492 | 0.1 | air | asphere |
| 14 | infinity | 0.4 | 1.5168 / 64.17 |  |
| 15 | infinity | 2.102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 2.2057E-02 | -3.32E-03 | 2.93E-04 | -1.2E-05 |
| 4 | 0 | 2.1159E-02 | 7.749E-03 | -1.58E-03 | 4.98E-04 |
| 5 | 0 | -2.3916E-02 | 4.073E-03 | -2.305E-03 | 3.97E-04 |
| 6 | 0 | -1.319E-03 | 8.23E-04 | 0 | 0 |
| 10 | 0 | -5.284E-03 | -1.539E-02 | 2.147E-03 | -1.2E-04 |
| 11 | 0 | -2.3519E-02 | 5.969E-03 | -1.652E-03 | 8.6E-05 |
| 12 | 0 | -6.2308E-02 | 1.6333E-02 | -2.216E-03 | 0 |
| 13 | 0 | -1.7908E-02 | -7.03E-04 | 7.52E-04 | -6.3E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | paraxial focus from the last surface of the table |  | 2.102 | mm | 0.023 | printed | last thickness of the lens table in text.md |
| f | focal length |  | 1.169 | mm | 0.00468 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The patent prints no focal length for this example. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Focal length: 1.169 mm follows from the table.
