# Miniature camera lens, 4 elements, 3.6 mm, f/2.5

- lens: US8817386B2/example-10
- source: US8817386B2
- example: Example 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.6
- f_number: 2.5
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd from the patent "Image capturing lens system".
It has 4 elements and 8 aspheric surfaces. The focal length is 3.6 mm at f/2.5, with a half field of
37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2.5 (focal length divided by entrance pupil diameter).
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.634060 | 0.473 | 1.544 / 55.9 | element 1, asphere |
| 2 | -83.275100 | 0.025 | air | asphere |
| 3 | infinity | 0.069 | air | stop |
| 4 | 3.872000 | 0.22 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.638780 | 0.516 | air | asphere |
| 6 | -7.556800 | 0.605 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.426490 | 0.823 | air | asphere |
| 8 | 1.722160 | 0.638 | 1.583 / 30.2 | element 4, asphere |
| 9 | 1.139610 | 0.5 | air | asphere |
| 10 | infinity | 0.3 | 1.516 / 64.1 | filter or cover glass |
| 11 | infinity | 0.304 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -9.88423 | 2.345E-01 | -1.58644E-01 | -8.61042E-02 | 3.95937E-01 | -1.82584E-01 | -3.5622E-01 | 2.68386E-01 |
| 2 | -2 | -2.39612E-02 | 1.34833E-01 | -5.61738E-01 | 1.77392E+00 | -3.12783E+00 | 1.91363E+00 | 2.40924E-01 |
| 4 | -2.17781 | -1.26095E-01 | 1.80874E-01 | 2.95093E-01 | -2.06698E+00 | 4.2039E+00 | -4.26889E+00 | 1.72244E+00 |
| 5 | -7.11416 | 6.64457E-02 | 9.74938E-02 | 9.11145E-02 | -7.31622E-01 | 1.50537E+00 | -1.38102E+00 | 4.01925E-01 |
| 6 | -0.000543 | -1.33159E-01 | 8.33445E-02 | -1.92901E-01 | 3.05608E-01 | -5.00057E-01 | 6.08376E-01 | -2.47089E-01 |
| 7 | -1.138091 | -2.14916E-01 | 0 | -4.86813E-01 | 5.23144E-01 | -3.03085E-01 | 4.92746E-02 | 0 |
| 8 | -2.70597 | -3.09771E-01 | 0 | -5.2789E-02 | 1.61661E-02 | -2.30225E-03 | 8.77015E-05 | 0 |
| 9 | -4.53932 | -1.44358E-01 | 0 | -2.32298E-02 | 4.88684E-03 | -5.54207E-04 | 2.63641E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.6 | mm | 0.0144 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 3.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
