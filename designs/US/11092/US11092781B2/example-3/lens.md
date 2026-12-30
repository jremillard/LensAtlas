# Miniature camera lens, 4 elements, 2.1 mm, f/1.322

- lens: US11092781B2/example-3
- source: US11092781B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 1.322
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 4 elements and 6 aspheric surfaces. The focal length is 2.1 mm at f/1.322, with a
half field of 15 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 1.322 (focal length divided by entrance pupil diameter).
- Half field: 15 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.102 | air | stop |
| 2 | 0.9640 | 0.694 | 1.526 / 56.27 | element 1 |
| 3 | 2.4770 | 0.203 | air | asphere |
| 4 | -4.0130 | 0.185 | 1.613 / 23.42 | element 2, asphere |
| 5 | -2.6530 | 0.243 | air | asphere |
| 6 | -1.1530 | 0.5 | 1.535 / 56.11 | element 3, asphere |
| 7 | -0.4670 | 0.1 | air | asphere |
| 8 | 1.4660 | 0.148 | 1.535 / 56.11 | element 4 |
| 9 | 0.4280 | 0.5 | air | asphere |
| 10 | infinity | 0.107 | 1.508 / 64.17 | filter or cover glass |
| 11 | infinity | 0.1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1 | -5.38E-03 | 1.3325E-01 | -1.29685E+00 | 2.05225E+00 | -1.36708E+00 |
| 4 | -1 | -1.3915E-01 | -5.9615E-01 | 3.09691E+00 | -4.37609E+00 | 2.11171E+00 |
| 5 | -1 | 2.3165E-01 | -1.38669E+00 | 1.026877E+01 | -2.34953E+01 | 2.35433E+01 |
| 6 | -1.82226 | 2.0244E-01 | -6.1768E-01 | 1.67688E+00 | -3.47853E+00 | 2.51798E+00 |
| 7 | -5.15824 | -2.3833E-01 | -9.1518E-01 | 4.20026E+00 | -6.60408E+00 | 3.18797E+00 |
| 9 | -5.32059 | -4.9449E-01 | 8.8575E-01 | -8.3834E-01 | 3.7631E-01 | -6.7E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.0084 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 85 percent of the aperture meet within 2.4 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
- In the table of aspheric terms A is the conic constant and B stands for r^4. Only so do the rays
  meet.
- The conic constants of the table are 1 + K in the formula used here: 1 is taken off. Only so do
  the rays meet.
