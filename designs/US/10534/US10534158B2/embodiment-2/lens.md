# Wide-angle camera lens, 7 elements, 1.442 mm, f/2

- lens: US10534158B2/embodiment-2
- source: US10534158B2
- example: Embodiment 2, table 2 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.442
- f_number: 2.0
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
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.302 | 1.3 | 1.835 / 42.720 |  |
| 2 | 4.12 | 1.69 | air |  |
| 3 | 21.964 | 0.61 | 1.512 / 56.300 | asphere |
| 4 | 1.99 | 1.984 | air | asphere |
| 5 | -2.088 | 0.6 | 1.544 / 56.190 | asphere |
| 6 | -10.611 | 0.08 | air | asphere |
| 7 | 3.9 | 1.287 | 1.583 / 30.181 | asphere |
| 8 | -4.498 | 0.257 | air | asphere |
| 9 | infinity | 0.24 | air | stop |
| 10 | 8.058 | 1.4 | 1.697 / 55.460 |  |
| 11 | -4.016 | 0.127 | air |  |
| 12 | 48.775 | 0.6 | 1.636 / 23.970 | asphere |
| 13 | 1.323 | 0.01 | 1.486 / 56.090 | cement, asphere |
| 14 | 1.323 | 2.515 | 1.544 / 56.190 | asphere |
| 15 | -4.323 | 1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.160 | filter |
| 17 | infinity | 0.7 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.160 | cover glass |
| 19 | infinity | 0.07 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 3.69247E-03 | -4.89447E-04 | 3.54733E-05 | -6.47121E-07 | 0 |
| 4 | 0 | 1.544E-03 | -1.00842E-03 | 3.0688E-04 | -2.33039E-04 | 0 |
| 5 | 0 | 1.24928E-02 | -6.74065E-04 | 1.67789E-03 | 0 | 0 |
| 6 | 0 | 9.89879E-03 | 2.50585E-04 | 7.96075E-04 | 0 | 0 |
| 7 | 0 | 1.67198E-02 | 3.57873E-03 | 1.11411E-03 | 0 | 0 |
| 8 | 0 | 3.29788E-02 | 2.05593E-03 | 3.96451E-03 | 0 | 0 |
| 12 | 0 | 4.5063E-03 | -4.03699E-04 | 5.88513E-05 | 0 | 0 |
| 13 | -0.789897 | 1.37812E-02 | -8.78518E-03 | 3.14215E-03 | -1.67173E-04 | -1.26885E-05 |
| 14 | -0.789897 | 1.37812E-02 | -8.78518E-03 | 3.14215E-03 | -1.67173E-04 | -1.26885E-05 |
| 15 | 0 | 1.11651E-02 | 8.48562E-04 | 4.40522E-04 | -2.22409E-04 | 2.7453E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.442 | mm | 0.00577 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance between the filter and the cover glass is printed as 1.5 for this lens. The first two
  embodiments have it exchanged: with 0.7 the length of the lens is 15.169 as the text says, and the
  rays meet at the printed image plane. With 1.5 the image is 0.8 away.
- The table was read by an AI from the text of the patent and traced before it was taken.
