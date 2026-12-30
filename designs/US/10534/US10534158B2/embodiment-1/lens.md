# Wide-angle camera lens, 7 elements, 1.43 mm, f/2, field 193.8 degrees

- lens: US10534158B2/embodiment-1
- source: US10534158B2
- example: Embodiment 1, table 1 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.43
- f_number: 2.0
- half_field_deg: 96.9
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens of plastic and glass lenses by Nidec Sankyo, for cameras in cars and for
surveillance. The last two lenses are cemented; the layer of cement is in the table.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number 2.0 (focal length divided by entrance pupil diameter).
- Half field: 96.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.317 | 1.3 | 1.835 / 42.720 |  |
| 2 | 4.161 | 1.661 | air |  |
| 3 | 20.84 | 0.61 | 1.512 / 56.300 | asphere |
| 4 | 1.948 | 1.986 | air | asphere |
| 5 | -2.093 | 0.6 | 1.544 / 56.190 | asphere |
| 6 | -9.947 | 0.08 | air | asphere |
| 7 | 4.111 | 1.265 | 1.583 / 30.181 | asphere |
| 8 | -4.464 | 0.229 | air | asphere |
| 9 | infinity | 0.392 | air | stop |
| 10 | 8.503 | 1.4 | 1.729 / 54.670 |  |
| 11 | -4.215 | 0.152 | air |  |
| 12 | 75.542 | 0.6 | 1.636 / 23.970 | asphere |
| 13 | 1.363 | 0.01 | 1.486 / 56.090 | cement, asphere |
| 14 | 1.363 | 2.819 | 1.544 / 56.190 | asphere |
| 15 | -3.897 | 0.126 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.160 | filter |
| 17 | infinity | 1.5 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.160 | cover glass |
| 19 | infinity | 0.07 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.79726E-03 | -4.90745E-04 | 3.52452E-05 | -6.14145E-07 | 0 |
| 4 | 0 | 1.27788E-03 | -1.62063E-03 | 6.0375E-04 | -3.26393E-04 | 0 |
| 5 | 0 | 1.49157E-02 | -6.82759E-04 | 1.57539E-03 | 0 | 0 |
| 6 | 0 | 1.31906E-02 | 2.03308E-03 | 7.56879E-04 | 0 | 0 |
| 7 | 0 | 1.47098E-02 | 4.61277E-03 | 1.15896E-03 | 0 | 0 |
| 8 | 0 | 2.61372E-02 | 1.08066E-03 | 3.80411E-03 | 0 | 0 |
| 12 | 0 | -1.34929E-04 | -4.49331E-04 | 5.85001E-05 | 0 | 0 |
| 13 | -0.8024 | 1.33408E-02 | -1.0228E-02 | 2.98919E-03 | -1.2771E-04 | -4.1462E-05 |
| 14 | -0.8024 | 1.33408E-02 | -1.0228E-02 | 2.98919E-03 | -1.2771E-04 | -4.1462E-05 |
| 15 | 0 | 8.99082E-03 | 3.38712E-04 | 4.61115E-04 | -1.98759E-04 | 2.28348E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.43 | mm | 0.00572 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance between the filter and the cover glass is printed as 0.7 for this lens. The first two
  embodiments have it exchanged: with 1.5 the length of the lens is 15.5 as the text says, and the
  rays meet at the printed image plane. With 0.7 the image is 0.8 away.
- The table was read by an AI from the text of the patent and traced before it was taken.
