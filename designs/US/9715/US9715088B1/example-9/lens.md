# Wide-angle lens, 6 elements, 3.16 mm, f/2.26

- lens: US9715088B1/example-9
- source: US9715088B1
- example: Example 9, TABLE-US-00024 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.16
- f_number: 2.26
- half_field_deg: 62
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.16 mm at f/2.26, with a half field of 62 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.26 (focal length divided by entrance pupil diameter).
- Half field: 62 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.826 | 0.831 | 1.589 / 61.3 | element 1, asphere |
| 2 | 1.416 | 2.364 | air | asphere |
| 3 | -10.532 | 2.085 | 1.535 / 55.8 | element 2, asphere |
| 4 | -4.485 | 0.174 | air | asphere |
| 5 | infinity | -0.031 | air | stop |
| 6 | 3.161 | 1.541 | 1.535 / 55.8 | element 3, asphere |
| 7 | -2.341 | 0.1 | air | asphere |
| 8 | -19.491 | 0.373 | 1.639 / 23.5 | element 4, asphere |
| 9 | 2.351 | 0.312 | air | asphere |
| 10 | 6.903 | 0.749 | 1.544 / 55.9 | element 5, asphere |
| 11 | -6.271 | 2.024 | air | asphere |
| 12 | -3.797 | 0.408 | 1.544 / 55.9 | element 6, asphere |
| 13 | -16.329 | 0.3 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 | filter or cover glass |
| 15 | infinity | 0.179 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.51327 | -3.3043E-03 | -1.0482E-03 | 7.6135E-05 | -2.0813E-06 | 0 | 0 |
| 2 | -0.65808 | 3.9373E-03 | -1.8097E-03 | -3.3951E-04 | 1.9819E-04 | 0 | 0 |
| 3 | -80.865 | -1.8012E-02 | 2.2715E-03 | -1.3105E-03 | 2.8849E-04 | 0 | 0 |
| 4 | -7.3659 | -1.4348E-02 | 5.4299E-03 | -1.366E-03 | 4.0792E-04 | 0 | 0 |
| 6 | 0.082795 | -4.9603E-03 | 3.979E-03 | -5.6149E-03 | 2.9776E-03 | 0 | 0 |
| 7 | -0.23205 | 2.4401E-02 | -2.4728E-02 | 1.3341E-02 | -4.2796E-03 | 0 | 0 |
| 8 | 80.49 | -7.1756E-02 | 4.5101E-02 | -3.6619E-02 | 1.9121E-02 | -5.7209E-03 | 7.8196E-04 |
| 9 | -12.05 | 2.3918E-03 | 1.0992E-02 | -6.5148E-03 | 2.2433E-03 | -4.3328E-04 | 4.4802E-05 |
| 10 | -62.075 | -9.6219E-03 | 4.184E-03 | -1.8877E-03 | 1.0844E-03 | -2.708E-04 | 1.6499E-05 |
| 11 | 5.1661 | -7.87E-03 | -1.7179E-03 | 2.7855E-03 | -1.5035E-03 | 5.0653E-04 | -5.9141E-05 |
| 12 | 0.068595 | -1.4925E-02 | -2.9748E-03 | 2.4978E-03 | -7.8989E-04 | 1.5137E-04 | -1.4345E-05 |
| 13 | -58.959 | 7.7724E-03 | -9.4586E-03 | 2.7429E-03 | -5.3504E-04 | 6.6059E-05 | -4.4728E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.16 | mm | 0.0126 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 2.2 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
