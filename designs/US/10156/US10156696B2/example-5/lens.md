# Wide-angle lens, 10 elements, 6.158 mm, f/1.47

- lens: US10156696B2/example-5
- source: US10156696B2
- example: Example 5, TABLE-US-00017 in text.md
- type: wide-angle lens
- elements: 10
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.158
- f_number: 1.47
- half_field_deg: 46.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It
has 10 elements and 2 aspheric surfaces. The focal length is 6.158 mm at f/1.47, with a half field
of 46.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 46.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.99105 | 2.776 | 1.717 / 55.65 | element 1 |
| 2 | 10.48858 | 5.323 | air |  |
| 3 | -16640.40688 | 2 | 1.58313 / 59.42 | element 2, asphere |
| 4 | 8.51464 | 9.899 | air | asphere |
| 5 | 76.50454 | 4.562 | 1.85001 / 43 | element 3 |
| 6 | -21.20513 | 0.484 | air |  |
| 7 | 18.82334 | 2.8 | 1.84999 / 32.72 | element 4 |
| 8 | 11.16714 | 1.685 | air |  |
| 9 | 12.6438 | 4.696 | 1.51999 / 51.25 | element 5 |
| 10 | 21.69527 | 5.278 | air |  |
| 11 | infinity | 2.493 | air | stop |
| 12 | 131.39214 | 2.959 | 1.85001 / 43 | element 6 |
| 13 | -24.91579 | 0.665 | air |  |
| 14 | 26.35139 | 1 | 1.85001 / 22.5 | element 7 |
| 15 | 11.09715 | 7.077 | 1.56438 / 62.52 | element 8 |
| 16 | -15.21968 | 0.2 | air |  |
| 17 | -13.74413 | 0.9 | 1.85001 / 22.5 | element 9 |
| 18 | -40.4068 | 3.554 | air |  |
| 19 | 18.85318 | 3.825 | 1.85001 / 37.7 | element 10 |
| 20 | 387.33998 | 5 | air |  |
| 21 | infinity | 1 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.669 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 3 | 0 | -2.6826717E-04 | 1.8523354E-03 | -1.0660658E-03 | 4.0265518E-04 | -8.1210512E-05 | 4.9364837E-06 | 8.4067174E-07 |
| 4 | 0 | -1.5246593E-18 | 1.5018533E-03 | -8.3930733E-04 | 2.4884196E-04 | 1.2640843E-06 | -1.9249018E-05 | 2.5589491E-06 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 3 | -1.125528E-07 | -6.0354058E-09 | 1.8517661E-09 | -3.6081193E-10 | 6.8809452E-11 | -1.7122569E-12 | -1.3796144E-12 |
| 4 | 6.1541397E-07 | -1.4073858E-07 | -9.0713915E-09 | 3.7506731E-09 | 8.6990718E-12 | -5.6319117E-11 | 1.7204671E-12 |

| surface | A17 | A18 | A19 | A20 |
|---|---|---|---|---|
| 3 | 2.0273566E-13 | -1.0786098E-14 | 1.4092009E-16 | 3.80473E-18 |
| 4 | 4.5558839E-13 | -2.317476E-14 | -1.5440675E-15 | 9.9244794E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.158 | mm | 0.0246 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
