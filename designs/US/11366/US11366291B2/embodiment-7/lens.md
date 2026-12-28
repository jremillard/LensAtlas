# Miniature camera lens, 3 elements, 1.796 mm, f/2.44

- lens: US11366291B2/embodiment-7
- source: US11366291B2
- example: Embodiment 7, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.796
- f_number: 2.44
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 3 elements and 6 aspheric surfaces. The focal length is 1.796 mm at f/2.44, with a half field
of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.291 | air | stop in the patent, stop |
| 2 | 1.054 | 0.719 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -2.618 | 0.207 | air | 2 in the patent, asphere |
| 4 | -0.751 | 0.312 | 1.6449 / 22.54 | 3 in the patent, element 2, asphere |
| 5 | -3.639 | 0.147 | air | 4 in the patent, asphere |
| 6 | 0.498 | 0.369 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 0.64 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.205 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0016492 | -7.2865E-02 | -1.0388E+00 | 2.3108E+01 | -3.2246E+02 | 2.2955E+03 | -7.0914E+03 | -5.7547E+03 |
| 3 | 10.52 | -2.6278E-01 | 2.5394E-01 | -6.4896E+01 | 1.085E+03 | -9.7168E+03 | 5.2514E+04 | -1.7217E+05 |
| 4 | -0.070612 | 1.2435E-01 | -2.9227E+00 | 7.4115E+00 | 2.1787E+02 | -2.1975E+03 | 1.1733E+04 | -4.105E+04 |
| 5 | 0.86105 | -3.2608E+00 | 2.7396E+01 | -1.967E+02 | 1.1164E+03 | -4.3927E+03 | 1.1675E+04 | -2.0034E+04 |
| 6 | -5.3717 | 1.9916E-02 | -4.0185E+00 | 8.1233E+00 | 1.7151E+01 | -1.5591E+02 | 4.8648E+02 | -8.4505E+02 |
| 7 | -1.5681 | -7.1261E-01 | -7.2927E-01 | 4.747E+00 | -9.1942E+00 | 1.0099E+01 | -6.8943E+00 | 2.9035E+00 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 8.965E+04 | -1.571E+05 |
| 3 | 3.1565E+05 | -2.4838E+05 |
| 4 | 8.4503E+04 | -7.4911E+04 |
| 5 | 1.9966E+04 | -8.7339E+03 |
| 6 | 7.9277E+02 | -3.1269E+02 |
| 7 | -6.9374E-01 | 7.2092E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.796 | mm | 0.00718 | printed | TABLE-US-00025 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.6 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
