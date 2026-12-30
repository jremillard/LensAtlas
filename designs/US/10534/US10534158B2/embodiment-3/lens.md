# Wide-angle camera lens, 7 elements, 1.514 mm, f/2, field 196 degrees

- lens: US10534158B2/embodiment-3
- source: US10534158B2
- example: Embodiment 3, table 3 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.514
- f_number: 2.0
- half_field_deg: 98.0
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
- Half field: 98 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.52 | 1.3 | 1.804 / 46.503 |  |
| 2 | 4.06 | 1.549 | air |  |
| 3 | 17.735 | 0.6 | 1.512 / 56.303 | asphere |
| 4 | 2.043 | 2.168 | air | asphere |
| 5 | -2.239 | 0.91 | 1.544 / 56.190 | asphere |
| 6 | -3.87 | 0.1 | air | asphere |
| 7 | 4.733 | 1.2 | 1.583 / 30.181 | asphere |
| 8 | -7.928 | 0.07 | air | asphere |
| 9 | infinity | 0.041 | air | stop |
| 10 | 5.81 | 1.37 | 1.697 / 55.460 |  |
| 11 | -4.79 | 0.194 | air |  |
| 12 | -11.365 | 0.6 | 1.636 / 23.972 | asphere |
| 13 | 1.656 | 0.01 | 1.486 / 56.091 | cement, asphere |
| 14 | 1.66 | 3.15 | 1.544 / 56.190 | asphere |
| 15 | -3.26 | 0.1 | air | asphere |
| 16 | infinity | 0.3 | 1.517 / 64.167 | filter |
| 17 | infinity | 1.268 | air |  |
| 18 | infinity | 0.4 | 1.517 / 64.167 | cover glass |
| 19 | infinity | 0.1 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.62938E-03 | -1.00742E-04 | 5.76641E-07 | 4.08623E-07 | 0 |
| 4 | 0 | 1.97891E-03 | -2.20252E-03 | 9.94003E-04 | -2.27543E-04 | 0 |
| 5 | 0 | -3.57342E-03 | 3.10515E-03 | 1.25888E-03 | -1.18601E-04 | 0 |
| 6 | 0 | 1.66339E-03 | 1.88961E-03 | 1.01346E-03 | -6.88478E-05 | 0 |
| 7 | 0 | 1.41158E-02 | 4.82545E-04 | 1.1749E-03 | 1.64542E-05 | 0 |
| 8 | 0 | 1.71427E-02 | -1.72501E-04 | 1.85787E-03 | -8.06772E-06 | 0 |
| 12 | 0 | 1.87909E-03 | -7.56706E-03 | 2.66793E-03 | -3.40064E-04 | 0 |
| 13 | -0.57063 | 7.096E-02 | -5.767E-02 | 2.028E-02 | -3.53471E-03 | 2.44895E-04 |
| 14 | -0.57063 | 7.096E-02 | -5.767E-02 | 2.028E-02 | -3.53471E-03 | 2.44895E-04 |
| 15 | 0 | 1.14165E-02 | -1.71444E-03 | 8.90429E-04 | -1.51674E-04 | 8.92879E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.514 | mm | 0.00606 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
