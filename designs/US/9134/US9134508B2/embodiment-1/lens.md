# Infrared lens, 3 elements, 3.96 mm, f/2.8

- lens: US9134508B2/embodiment-1
- source: US9134508B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: infrared lens
- elements: 3
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 3.96
- f_number: 2.8
- half_field_deg: 28.04
- wavelength_um: 0.852
- reading: program

## Description

An infrared lens by KOLEN CO., LTD. from the patent "Imaging lens system". It has 3 elements and 6
aspheric surfaces. The focal length is 3.96 mm at f/2.8, with a half field of 28.04 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.852 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.04 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.9953 | 0.6971 | 1.5238 / 55.7282 | 2 in the patent, element 1, asphere |
| 2 | 4.3884 | 0.1 | air | 3 in the patent, asphere |
| 3 | infinity | 0.6053 | air | stop in the patent, stop |
| 4 | -2.6292 | 0.25 | 1.5238 / 55.7282 | 5 in the patent, element 2, asphere |
| 5 | 3.5273 | 0.3233 | air | 6 in the patent, asphere |
| 6 | -2.5964 | 0.25 | 1.5238 / 55.7282 | 7 in the patent, element 3, asphere |
| 7 | -5.2291 | 0.7 | air | 8 in the patent, asphere |
| 8 | infinity | 0.3 | 1.5098 / 64.1664 | 9 in the patent |
| 9 | infinity | 0.2243 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.5172 | 4.83E-02 | 3.11E-02 | 6.2E-02 | -1.94E-02 | 1.43E-02 | 9.01E-02 | 3.4E-03 |
| 2 | 1.7691 | 3.31E-02 | 8.33E-05 | 3.567E-01 | -4.799E-01 | -1.3859E+00 | 5.403E-01 | 8.4537E+00 |
| 4 | 0 | -2.962E-01 | 3.188E-01 | -1.9411E+00 | 0 | 0 | 0 | 0 |
| 5 | 27.1168 | -6.24E-02 | 4.151E-01 | 2.819E-01 | -1.648E+00 | 4.2046E+00 | 0 | 0 |
| 6 | -68.1045 | -9.133E-01 | 2.3141E+00 | -4.5741E+00 | 5.9859E+00 | 0 | 0 | 0 |
| 7 | -53.8644 | -3.253E-01 | 5.406E-01 | -6.61E-01 | 4.342E-01 | 1.089E-01 | 0 | 0 |

| surface | A18 | A20 |
|---|---|---|
| 1 | -2.013E-01 | 2.73E-01 |
| 2 | 1.06153E+01 | -4.01114E+01 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |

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
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces, wavelength.
- Indices are for the near infrared (aberrations are given for 872, 852 and 832 nm). Table 7's
  viewing angle 28.04 deg is read as the half field (tan 0.54).
