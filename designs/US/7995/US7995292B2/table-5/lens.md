# Miniature camera lens, 4 elements, 4.6 mm, f/2

- lens: US7995292B2/table-5
- source: US7995292B2
- example: Table 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.6
- f_number: 2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Image pickup lens and image pickup
apparatus". It has 4 elements and 6 aspheric surfaces. The focal length is 4.6 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 2 (focal length divided by entrance pupil diameter).
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.786 | 0.6 | 1.583 / 59.4 | element 1, asphere |
| 2 | 144.886 | 0.1 | air |  |
| 3 | infinity | 0.1 | air | stop |
| 4 | -100.000 | 0.5 | 1.589 / 29.9 | element 2 |
| 5 | 2.999 | 0.98 | air | asphere |
| 6 | -4.991 | 0.9 | 1.530 / 55.8 | element 3, asphere |
| 7 | -1.643 | 0.1 | air | asphere |
| 8 | 3.546 | 0.65 | 1.530 / 55.8 | element 4, asphere |
| 9 | 1.283 | 0.72 | air | asphere |
| 10 | infinity | 0.15 | 1.519 / 64.3 | filter or cover glass |
| 11 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.3333 | 7.381E-03 | 5.5E-03 | -3.316E-03 | 1.397E-03 |
| 5 | 1.018 | 2.969E-02 | 1.226E-02 | 4.661E-03 | 4.232E-03 |
| 6 | 0 | 2.862E-02 | -3.892E-02 | 5.1E-03 | 5.553E-04 |
| 7 | -1.111 | 6.348E-02 | -2.32E-02 | 3.306E-03 | 0 |
| 8 | -44.907 | -6.466E-02 | 2.447E-02 | -3.903E-03 | 2.297E-04 |
| 9 | -6.812 | -4.324E-02 | 7.817E-03 | -9.52E-04 | 3.776E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.6 | mm | 0.102 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rays in the inner 75 percent of the aperture meet within 5.1 micrometers (rms). Rays at the edge
  of the full aperture do not meet: the aspheric terms are printed with few digits or the aperture
  is smaller in use.
