# Miniature camera lens, 6 elements, 3.489 mm, f/2.2

- lens: US11163138B2/embodiment-3
- source: US11163138B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.489
- f_number: 2.2
- half_field_deg: 40.19
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens
comprising six lenses of −+++−+ refractive powers". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.489 mm at f/2.2, with a half field of 40.19 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.185 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.682 | 0.215 | 1.6713 / 19.24 | 1 in the patent, element 1, asphere |
| 3 | 1.28 | 0.051 | air | 2 in the patent, asphere |
| 4 | 1.467 | 0.501 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 8.605 | 0.149 | air | 4 in the patent, asphere |
| 6 | 2.358 | 0.277 | 1.497 / 81.55 | 5 in the patent, element 3, asphere |
| 7 | 3.201 | 0.338 | air | 6 in the patent, asphere |
| 8 | -3.593 | 0.345 | 1.883 / 40.77 | 7 in the patent, element 4, asphere |
| 9 | -2.385 | 0.378 | air | 8 in the patent, asphere |
| 10 | -0.761 | 0.25 | 1.6613 / 20.37 | 9 in the patent, element 5, asphere |
| 11 | -1.133 | 0.035 | air | 10 in the patent, asphere |
| 12 | 1.472 | 0.997 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.45 | 0.793 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.63023 | -1.0796E-01 | 5.0079E-02 | -8.3537E-02 | -1.3649E-02 | 2.9669E-02 | 9.2694E-02 | -9.537E-02 |
| 3 | -2.5307 | -1.1565E-01 | 2.0439E-01 | -1.6266E-01 | -3.4269E-01 | 2.6549E-01 | 6.3112E-01 | -5.9363E-01 |
| 4 | 0.93814 | -2.0067E-01 | 2.0036E-01 | -2.3206E-01 | -1.4117E-01 | 1.3599E-01 | 1.917E-01 | -1.6167E-01 |
| 5 | -0.035 | -1.4297E-01 | 1.2235E-02 | 7.9564E-03 | 2.1205E-02 | -6.3443E-02 | -6.8251E-02 | 1.5399E-01 |
| 6 | -4.8663 | -2.0065E-01 | 4.243E-03 | -8.1157E-02 | 1.2032E-01 | 3.1605E-02 | -1.3603E-01 | 8.943E-02 |
| 7 | 0.24358 | -8.4122E-02 | -1.0231E-01 | 4.4017E-03 | 7.2199E-02 | -1.6464E-02 | -6.0169E-02 | 5.0925E-02 |
| 8 | 0 | -1.4701E-01 | 1.6323E-02 | -4.3327E-02 | -1.7764E-02 | 5.0235E-02 | 7.1336E-02 | -5.1226E-02 |
| 9 | 2.9567 | -9.6393E-02 | 2.5934E-02 | 1.2612E-02 | -1.1264E-02 | 1.8071E-02 | 1.0563E-02 | 2.3332E-03 |
| 10 | -4.666 | -5.3315E-02 | -1.7623E-02 | -1.5046E-02 | 1.1314E-02 | -3.3457E-04 | -4.7026E-03 | -9.4773E-04 |
| 11 | -4.9069 | 1.2261E-02 | -1.4954E-02 | 1.6874E-03 | 1.5334E-03 | 4.2435E-04 | 4.1623E-04 | -1.4636E-04 |
| 12 | -0.12791 | -1.0593E-01 | 1.7405E-02 | 1.6657E-04 | -3.042E-03 | -3.8464E-06 | -1.0149E-05 | 1.4935E-06 |
| 13 | -6.1942 | -4.643E-02 | 9.5723E-03 | -1.679E-03 | 1.2365E-04 | -2.0057E-06 | -4.7513E-07 | 2.1765E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.489 | mm | 0.014 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 40.185 deg | 2.933 | mm | 0.0587 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
- **Doubtful value** `ih` (no ray gets through): no ray gets through at this field.
- Surface 13, A16 is printed 2.1765E-03 and used as 2.1765E-08, in line with the terms before it. As
  printed the light spot is 4 times larger.
