# Telephoto lens, 4 elements, 11.78 mm, f/3.47

- lens: US12044824B2/example-1
- source: US12044824B2
- example: Example 1, TABLE-US-00001 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 11.78
- f_number: 3.47
- half_field_deg: 9.75
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by an unnamed owner from the patent "Optical lens assembly and photographing
module". It has 4 elements and 8 aspheric surfaces. The focal length is 11.78 mm at f/3.47, with a
half field of 9.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- F-number 3.47 (focal length divided by entrance pupil diameter).
- Half field: 9.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.806 | 1.499 | 1.54 / 56 | element 1, asphere |
| 2 | 21.331 | 0.14 | air | asphere |
| 3 | infinity | 0.02 | air | stop |
| 4 | 10.918 | 0.864 | 1.66 / 20.37 | element 2, asphere |
| 5 | 3.823 | 0.345 | air | asphere |
| 6 | 9.732 | 1.5 | 1.54 / 56 | element 3, asphere |
| 7 | 5.609 | 0.513 | air | asphere |
| 8 | -3.549 | 1 | 1.66 / 20.37 | element 4, asphere |
| 9 | -3.849 | 0.889 | air | asphere |
| 10 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 11 | infinity | 4.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.51324 | 8.5539E-04 | 6.6255E-04 | -3.4726E-04 | 8.9916E-05 | -1.2021E-05 | 0 | 0 |
| 2 | 0 | -1.1217E-02 | 8.9107E-03 | -3.6657E-03 | 6.1405E-04 | -3.8211E-05 | 0 | 0 |
| 4 | 21.886 | -1.1041E-02 | 1.1259E-02 | -4.2634E-03 | 5.2369E-04 | 0 | 0 | 0 |
| 5 | -1.6527 | 1.0399E-03 | 9.5456E-03 | -4.3894E-03 | 5.7039E-03 | -4.9698E-03 | 1.2793E-03 | 0 |
| 6 | 0 | -9.6162E-03 | -3.7962E-03 | 1.1706E-02 | -4.6777E-03 | -4.1428E-03 | 3.5234E-03 | -7.753E-04 |
| 7 | 0 | -1.907E-02 | 9.2483E-03 | -1.9858E-02 | 1.0736E-02 | -3.9536E-03 | 4.3037E-04 | -1.6124E-03 |
| 8 | 0 | -4.3915E-02 | -7.3654E-03 | -8.7782E-03 | -8.5338E-04 | -3.1082E-03 | 5.4135E-03 | -4.8377E-03 |
| 9 | 3.4821 | -1.0001E-02 | 8.2858E-04 | -1.2825E-03 | 5.8501E-04 | 2.0171E-04 | -2.5552E-04 | 6.3565E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.78 | mm | 0.23 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.20, 1.544 for 1.54 / 56
  the focal length is 11.79 mm and the rays meet; with the printed ones it is 11.99 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
