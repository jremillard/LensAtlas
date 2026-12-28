# Miniature camera lens, 7 elements, 4.52 mm, f/1.61

- lens: US9063318B2/example-5
- source: US9063318B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: 1.61
- half_field_deg: 32.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 4.52 mm at f/1.61, with a half field of 32.5 degrees.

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
- Half field: 32.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.932 | 0.416 | 1.5346 / 56.16 | element 1, asphere |
| 2 | 2.205 | 0.356 | air | asphere |
| 3 | infinity | -0.31 | air | stop |
| 4 | 2.83 | 0.825 | 1.5438 / 55.57 | element 2, asphere |
| 5 | -4.537 | 0.025 | air | asphere |
| 6 | 2.674 | 0.281 | 1.6355 / 23.911 | element 3, asphere |
| 7 | 1.225 | 0.227 | air | asphere |
| 8 | 10.737 | 0.391 | 1.5438 / 55.57 | element 4, asphere |
| 9 | -6.667 | 0.516 | air | asphere |
| 10 | -2.02 | 0.502 | 1.6142 / 25.577 | element 5, asphere |
| 11 | -2.331 | 0.027 | air | asphere |
| 12 | 2.411 | 0.431 | 1.5438 / 55.57 | element 6, asphere |
| 13 | 5.386 | 0.492 | air | asphere |
| 14 | -5.074 | 0.3 | 1.5438 / 55.57 | element 7, asphere |
| 15 | 4.201 | 0.06 | air | asphere |
| 16 | infinity | 0.3 | 1.5168 / 64.198 |  |
| 17 | infinity | 0.661 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.581E-02 | -1.347E-02 | 3.083E-03 | -7.892E-03 | 3.742E-03 | -5.421E-04 | -7.174E-06 |
| 2 | 0 | -3.076E-02 | -1.72E-02 | -1.057E-03 | 3.389E-04 | 2.804E-04 | 7.598E-05 | -5.35E-05 |
| 4 | 0 | 1.753E-02 | -3.147E-03 | 6.771E-03 | -3.134E-04 | -4.051E-04 | 4.239E-05 | 3.405E-05 |
| 5 | 0 | 8.382E-02 | -3.551E-02 | 3.978E-03 | 5.493E-03 | -2.306E-03 | 2.229E-04 | -1.593E-08 |
| 6 | -23.63 | -7.444E-02 | 5.772E-03 | 7.923E-03 | 2.625E-04 | -8.276E-04 | 2.057E-07 | -1.165E-10 |
| 7 | -5.113 | 3.365E-03 | -2.559E-02 | 2.2E-02 | 2.594E-03 | -8.566E-03 | 4.791E-03 | 1.044E-10 |
| 8 | 0 | 1.333E-01 | -2.718E-02 | -2.275E-02 | 4.214E-03 | 7.364E-03 | -3.03E-03 | 0 |
| 9 | 0 | 1.166E-01 | 8.934E-03 | -2.356E-02 | 6.432E-03 | 8.451E-05 | -3.635E-04 | 0 |
| 10 | 0 | 1.803E-01 | -1.183E-01 | 4.581E-02 | -3.826E-03 | -1.811E-03 | -3.018E-05 | 1.393E-04 |
| 11 | -1.241 | 2.747E-02 | -2.152E-02 | 4.305E-04 | 3.976E-03 | -3.477E-04 | 1.946E-05 | -8.192E-05 |
| 12 | -11.34 | -1.147E-02 | -3.964E-02 | 7.44E-03 | 3.038E-04 | -1.288E-04 | -3.962E-07 | 2.395E-06 |
| 13 | 0 | 5.069E-03 | -4.732E-02 | 1.442E-02 | -2.197E-03 | 1.423E-04 | -5.039E-07 | 2.55E-06 |
| 14 | 1.286 | -6.218E-02 | 1.439E-02 | -1.796E-04 | 5.922E-07 | -2.141E-05 | 1.447E-06 | 4.262E-08 |
| 15 | -29.74 | -5.562E-02 | 1.107E-02 | -1.025E-03 | 4.355E-05 | -6.258E-06 | -8.289E-07 | 2.121E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
