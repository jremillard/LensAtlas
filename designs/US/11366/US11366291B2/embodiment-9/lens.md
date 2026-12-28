# Miniature camera lens, 3 elements, 1.976 mm, f/2.44

- lens: US11366291B2/embodiment-9
- source: US11366291B2
- example: Embodiment 9, TABLE-US-00033 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.976
- f_number: 2.44
- half_field_deg: 38.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens".
It has 3 elements and 6 aspheric surfaces. The focal length is 1.976 mm at f/2.44, with a half field
of 38.2 degrees.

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
- Half field: 38.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.032 | air | stop in the patent, stop |
| 2 | 1.142 | 0.462 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -3.277 | 0.304 | air | 2 in the patent, asphere |
| 4 | -0.722 | 0.257 | 1.6449 / 22.54 | 3 in the patent, element 2, asphere |
| 5 | -2.515 | 0.184 | air | 4 in the patent, asphere |
| 6 | 0.769 | 0.822 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | 1.195 | 0.3 | air | 6 in the patent, asphere |
| 8 | infinity | 0.21 | 1.5168 / 64.17 | 7 in the patent |
| 9 | infinity | 0.149 | air | 8 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.0031035 | -1.9625E-01 | -1.6911E+00 | 3.1075E+01 | -6.4128E+02 | 7.7405E+03 | -5.8438E+04 | 2.648E+05 |
| 3 | 12.177 | -7.3386E-01 | -6.3273E-01 | 6.1439E+00 | -1.9727E+02 | 2.4209E+03 | -1.6585E+04 | 6.6328E+04 |
| 4 | 0.31473 | -2.0873E+00 | 2.2366E+01 | -2.0744E+02 | 1.5417E+03 | -5.2233E+03 | 6.3392E+02 | 4.7028E+04 |
| 5 | 7.9415 | -3.6511E+00 | 2.7135E+01 | -1.6139E+02 | 8.0562E+02 | -2.7955E+03 | 7.07E+03 | -1.3195E+04 |
| 6 | -9.1341 | -7.6838E-01 | 1.4834E+00 | -1.6973E+00 | 1.6964E+00 | -1.981E+00 | 2.0021E+00 | -1.2565E+00 |
| 7 | -1.0371 | -4.4861E-01 | 1.1245E-01 | 4.5393E-01 | -8.4913E-01 | 7.8323E-01 | -4.3075E-01 | 1.4116E-01 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -6.6051E+05 | 6.8673E+05 |
| 3 | -1.455E+05 | 1.3409E+05 |
| 4 | -1.2465E+05 | 1.0237E+05 |
| 5 | 1.5928E+04 | -8.882E+03 |
| 6 | 4.1574E-01 | -5.5562E-02 |
| 7 | -2.5305E-02 | 1.9023E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.976 | mm | 0.0079 | printed | TABLE-US-00033 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.2 deg | 1.75 | mm | 0.035 | printed | TABLE-US-00033 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
