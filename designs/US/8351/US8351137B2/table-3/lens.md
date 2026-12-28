# Miniature camera lens, 3 elements, 1 mm, f/2.8

- lens: US8351137B2/table-3
- source: US8351137B2
- example: Table 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Himax Technologies Limited from the patent "Micro-lens module". It has 3
elements and 5 aspheric surfaces. The focal length is 1 mm at f/2.8, with a half field of 30
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.543 | 0.062 | 1.52 / 40 | element 1, asphere |
| 2 | infinity | 0.113 | 1.5 / 70 |  |
| 3 | infinity | 0.252 | air | stop |
| 4 | -0.559 | 0.218 | 1.52 / 40 | element 2, asphere |
| 5 | -0.412 | 0.037 | air | asphere |
| 6 | 1.058 | 0.268 | 1.52 / 40 | element 3, asphere |
| 7 | 0.419 | 0.32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.985344 | 3.9830692E-01 | 7.9734491E+01 | -4.2934651E+03 | 1.269583E+05 | -2.1636741E+06 | 2.0373372E+07 | -8.4342272E+07 |
| 4 | 1.009072 | 3.8627566E+00 | -9.9620944E+01 | 3.3191778E+03 | -2.3083127E+04 | -1.81668E+05 | 3.0436251E+06 | -1.1724432E+07 |
| 5 | -0.3657169 | -1.3213484E+00 | 4.1887818E+01 | 2.4293475E+02 | -1.8596716E+03 | 6.5581914E+04 | -7.3004887E+05 | 2.1797346E+06 |
| 6 | -26.07048 | -8.3314915E+00 | 5.0785626E+01 | -8.7098172E+01 | -3.4610506E+02 | -9.4494374E+02 | 2.2733869E+04 | -6.5926447E+04 |
| 7 | -4.562179 | -4.111591E+00 | 1.6799286E+01 | -5.380389E+01 | 7.1812073E+01 | -2.4609396E+02 | 1.238599E+03 | -1.9430817E+03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants, aspheric terms.
