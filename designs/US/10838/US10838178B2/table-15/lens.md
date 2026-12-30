# Wide-angle lens, 6 elements, 1.061 mm

- lens: US10838178B2/table-15
- source: US10838178B2
- example: Table 8-1, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.061
- half_field_deg: 88
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Sony Corporation from the patent "Imaging lens". It has 6 elements and 10
aspheric surfaces. The focal length is 1.061 mm, with a half field of 88 degrees.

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
- Half field: 88 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.180 | 1.3 | 1.589 / 61.3 | element 1 |
| 2 | 3.500 | 1.771 | air |  |
| 3 | 315.082 | 0.582 | 1.544 / 55.5 | element 2, asphere |
| 4 | 1.444 | 1.3 | air | asphere |
| 5 | -3.533 | 1.345 | 1.64 / 23.5 | element 3, asphere |
| 6 | -2.259 | 0.384 | air | asphere |
| 7 | infinity | 0.584 | air | stop |
| 8 | 3.075 | 1.254 | 1.544 / 55.5 | element 4, asphere |
| 9 | -1.496 | 0.066 | air | asphere |
| 10 | -2.416 | 0.48 | 1.64 / 23.5 | element 5, asphere |
| 11 | 1.772 | 0.053 | air | asphere |
| 12 | 1.949 | 1.616 | 1.544 / 55.5 | element 6, asphere |
| 13 | -1.932 | 1.036 | air | asphere |
| 14 | infinity | 0.9 | 1.5168 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -1 | -4.9703E-03 | -4.4717E-04 | 2.5517E-05 | 3.8171E-07 |
| 4 | -1 | 2.4921E-02 | -4.6307E-02 | 3.4056E-02 | -1.353E-02 |
| 5 | -1 | -4.1003E-02 | -2.0725E-02 | 1.0995E-02 | -2.9826E-04 |
| 6 | -1 | -1.7391E-02 | 1.6124E-02 | -7.8126E-03 | 2.6098E-03 |
| 8 | -1 | 1.241E-02 | 1.5217E-02 | 3.8469E-03 | -8.8489E-03 |
| 9 | -1 | -3.1065E-02 | 1.0001E-01 | -3.706E-02 | 3.5773E-04 |
| 10 | -1 | -1.3903E-01 | 8.1622E-02 | -3.6918E-02 | 1.7936E-03 |
| 11 | -1 | -1.1076E-01 | 1.9145E-02 | -6.1291E-03 | -2.9473E-04 |
| 12 | -1 | -8.3053E-02 | 2.5265E-02 | -6.3226E-03 | 4.997E-04 |
| 13 | -1 | 5.7886E-03 | 2.7944E-03 | 4.3952E-03 | 4.8272E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.061 | mm | 0.00424 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
