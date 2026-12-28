# Camera lens, 10 elements, 28.409 mm, f/2.14

- lens: US10416410B2/example-5
- source: US10416410B2
- example: Example 5, TABLE-US-00013 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 28.409
- f_number: 2.14
- half_field_deg: 27.9
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
10 elements and 4 aspheric surfaces. The focal length is 28.409 mm at f/2.14, with a half field of
27.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 27.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.34047 | 1.2 | 1.72916 / 54.68 | element 1 |
| 2 | 16.73783 | 5.344 | air |  |
| 3 | 70.71428 | 1.8 | 1.95906 / 17.47 | element 2 |
| 4 | 116.11504 | 1 | air |  |
| 5 | 16.77733 | 5.584 | 1.59522 / 67.73 | element 3 |
| 6 | -114.10029 | 5 | air |  |
| 7 | infinity | 4.613 | air | stop |
| 8 | -47.47631 | 1.6 | 1.68893 / 31.08 | element 4, asphere |
| 9 | 42.25305 | 0.7 | air | asphere |
| 10 | -1216.23562 | 3.01 | 1.816 / 46.62 | element 5 |
| 11 | -13.11196 | 1.21 | 1.69895 / 30.13 | element 6 |
| 12 | 72.82926 | 4.25 | 1.883 / 40.76 | element 7 |
| 13 | -14.8805 | 2.664 | air |  |
| 14 | -17.41817 | 1.9 | 1.7495 / 35.33 | element 8, asphere |
| 15 | -51.31171 | 5.359 | air | asphere |
| 16 | -24.99882 | 1.26 | 1.54072 / 47.23 | element 9 |
| 17 | 59.6803 | 3.421 | 1.883 / 40.76 | element 10 |
| 18 | -54.17958 | 13.194 | air |  |
| 19 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 20 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 8 | 0 | -2.6358151E-05 | -1.6007327E-04 | 8.2838372E-06 | -1.47043E-06 | -1.5245859E-07 | 2.6691388E-09 | 1.7367497E-09 |
| 9 | 0 | 9.9932268E-06 | 2.6916593E-05 | -7.9207287E-07 | 3.950249E-07 | 7.691964E-09 | -2.9265854E-09 | -6.9829293E-10 |
| 14 | 0 | 3.0169272E-04 | -2.456039E-05 | 1.4856131E-04 | -6.6107467E-05 | 2.343233E-05 | -4.2881216E-06 | -5.4066612E-07 |
| 15 | 0 | 3.9921915E-04 | -3.0965443E-04 | 2.3830248E-04 | -2.0997155E-05 | -1.8280457E-05 | 5.3022501E-06 | 3.7550468E-08 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 8 | 1.664792E-10 | -4.8323813E-12 | -3.1933715E-12 | -5.282009E-13 | -5.0506382E-14 | -1.3478646E-15 | 8.1070575E-16 |
| 9 | -3.2894542E-11 | -1.6774231E-12 | 4.4940648E-13 | 9.8811163E-14 | 1.2968172E-14 | 4.0300104E-16 | -1.5921352E-16 |
| 14 | 3.792481E-07 | -3.7095156E-08 | -8.3828509E-09 | 1.7694057E-09 | 3.686547E-11 | -2.9877043E-11 | 1.0018665E-12 |
| 15 | -2.022781E-07 | 2.0097257E-08 | 2.7059801E-09 | -5.2932595E-10 | -4.3173861E-12 | 5.4613956E-12 | -1.8980798E-13 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 8 | 1.8278972E-16 | 2.5215966E-17 | 1.3526914E-18 | -7.4721794E-19 |
| 9 | 7.3347944E-18 | -1.587936E-18 | -4.6379223E-19 | 3.4489233E-20 |
| 14 | 2.2788069E-13 | -1.3506584E-14 | -6.8067052E-16 | 5.0860833E-17 |
| 15 | -2.3285343E-14 | 1.3803715E-15 | 2.6571022E-17 | -2.3612604E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.409 | mm | 0.114 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
