# Camera lens, 9 elements, 12.413 mm, f/1.86

- lens: US10139588B2/example-2
- source: US10139588B2
- example: Example 2, TABLE-US-00004 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.413
- f_number: 1.86
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and optical apparatus". It has 9
elements and 2 aspheric surfaces. The focal length is 12.413 mm at f/1.86, with a half field of 24.7
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.77827 | 1 | 1.59551 / 39.23 | element 1 |
| 2 | 9.17144 | 2.507 | air |  |
| 3 | 27.29638 | 2.5 | 1.56867 / 58.27 | element 2, asphere |
| 4 | 8.34102 | 8.947 | air | asphere |
| 5 | 25.34528 | 1.884 | 1.51742 / 52.42 | element 3 |
| 6 | 15.4358 | 5.947 | 1.8515 / 40.78 | element 4 |
| 7 | 298.60525 | 9.791 | air |  |
| 8 | infinity | 1.743 | air | stop |
| 9 | 19.69917 | 3.205 | 1.7725 / 49.61 | element 5 |
| 10 | -296.5616 | 0.478 | air |  |
| 11 | 225.71758 | 1 | 1.84666 / 23.78 | element 6 |
| 12 | 15.19013 | 1.029 | air |  |
| 13 | infinity | 3.939 | 1.618 / 63.38 | element 7 |
| 14 | -8.985 | 1 | 1.90366 / 31.31 | element 8 |
| 15 | -17.24294 | 0.1 | air |  |
| 16 | 22.82966 | 1.751 | 1.8515 / 40.78 | element 9 |
| 17 | -765.66939 | 13 | air |  |
| 18 | infinity | 1 | 1.51633 / 64.14 |  |
| 19 | infinity | 3.934 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 2.1684043E-19 | 3.9301997E-06 | 8.7377865E-05 | -6.6176241E-06 | -5.0943696E-06 | 6.9328238E-07 | 1.7488806E-07 |
| 4 | 0 | 5.5511151E-18 | -4.7889738E-04 | 6.5524495E-04 | -2.9927732E-04 | 3.3153527E-05 | 1.781744E-05 | -5.6183226E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -3.121437E-08 | -3.7133691E-09 | 7.7030962E-10 | 4.9485354E-11 | -1.1092209E-11 | -4.0371898E-13 | 9.2373403E-14 |
| 4 | -1.2258912E-07 | 2.3116373E-07 | -1.4152861E-08 | -4.658052E-09 | 4.7372935E-10 | 5.0721667E-11 | -6.5759931E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 1.8439339E-15 | -4.0977508E-16 | -3.6104083E-18 | 7.4376616E-19 |
| 4 | -2.8688608E-13 | 4.3608396E-14 | 6.6222751E-16 | -1.1337985E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.413 | mm | 0.0497 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.7 deg | 5.5 | mm | 0.11 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `ih` (calculated 5.75551): a real chief ray at the printed half angle lands at
  5.75 mm (example 5 reaches 5.5 at 19.2 deg), in all five examples; 2ω and Ymax do not agree in the
  patent.
