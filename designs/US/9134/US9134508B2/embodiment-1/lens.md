# Miniature camera lens, 3 elements, 3.96 mm, f/2.8

- lens: US9134508B2/embodiment-1
- source: US9134508B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 2.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KOLEN CO., LTD. from the patent "Imaging lens system". It has 3 elements
and 6 aspheric surfaces. The focal length is 3.96 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.8 | 3.96 | air |  |
| 2 | 0.9953 | 0.6971 | 1.5238 / 55.7282 | element 1, asphere |
| 3 | 4.3884 | 0.1 | air | asphere |
| 4 | infinity | 0.6053 | air | stop in the patent, stop |
| 5 | -2.6292 | 0.25 | 1.5238 / 55.7282 | element 2, asphere |
| 6 | 3.5273 | 0.3233 | air | asphere |
| 7 | -2.5964 | 0.25 | 1.5238 / 55.7282 | element 3, asphere |
| 8 | -5.2291 | 0.7 | air | asphere |
| 9 | infinity | 0.3 | 1.5098 / 64.1664 |  |
| 10 | infinity | 0.2243 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5172 | 4.83E-02 | 3.11E-02 | 6.2E-02 | -1.94E-02 | 7.95E-02 | 9.01E-02 | 3.4E-03 |
| 3 | 1.7691 | 3.31E-02 | 8.33E-05 | 3.567E-01 | -4.799E-01 | -5.469E-01 | 5.403E-01 | 8.4537E+00 |
| 5 | 0 | -2.962E-01 | 3.188E-01 | -1.9411E+00 | -8.6453E+00 | -3.47736E+01 | 2.62057E+01 | 2.746955E+02 |
| 6 | 27.1168 | -6.24E-02 | 4.151E-01 | 2.819E-01 | -1.648E+00 | 3.0313E+00 | 2.50121E+01 | 2.97051E+01 |
| 7 | -68.1045 | -9.133E-01 | 2.3141E+00 | -4.5741E+00 | 5.9859E+00 | 5.7582E+00 | -1.30947E+01 | -7.429E-01 |
| 8 | -53.8644 | -3.253E-01 | 5.406E-01 | -6.61E-01 | 4.342E-01 | -2.405E-01 | -1.2009E+00 | 1.3057E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -2.013E-01 | 2.73E-01 |
| 3 | 1.06153E+01 | -4.01114E+01 |
| 5 | 6.804705E+02 | -2.8376044E+03 |
| 6 | -5.41308E+01 | -4.257552E+02 |
| 7 | -7.69685E+01 | 1.259E-01 |
| 8 | 6.3083E+00 | -6.2813E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.96 | mm | 0.0158 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
