# Infrared lens, 4 elements, 2.41 mm, f/1.51

- lens: US10634873B2/embodiment-9
- source: US10634873B2
- example: Embodiment 9, TABLE-US-00032 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 2.41
- f_number: 1.51
- half_field_deg: 43.2
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 4
elements and 8 aspheric surfaces. The focal length is 2.41 mm at f/1.51, with a half field of 43.2
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.85 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.228 | air | stop |
| 2 | 1.436 | 0.505 | 1.704 / 29.2 | element 1, asphere |
| 3 | 2.759 | 0.318 | air | asphere |
| 4 | 203.542 | 0.38 | 1.637 / 20.4 | element 2, asphere |
| 5 | -6.252 | 0.248 | air | asphere |
| 6 | -1.025 | 0.525 | 1.619 / 23.3 | element 3, asphere |
| 7 | -0.795 | 0.01 | air | asphere |
| 8 | 1.384 | 0.428 | 1.629 / 21.8 | element 4, asphere |
| 9 | 0.817 | 0.5 | air | asphere |
| 10 | infinity | 0.08 | 1.51 / 64.2 |  |
| 11 | infinity | 0.493 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.3343 | 3.5787E-02 | 1.7787E-01 | -6.5441E-01 | 1.0055E+00 | -5.4588E-01 | -1.7034E-01 | 0 |
| 3 | 6.3565 | -4.9881E-02 | -4.0814E-01 | 1.5443E+00 | -5.2769E+00 | 8.1632E+00 | -6.6066E+00 | 2.2806E+00 |
| 4 | -89.972 | -3.0267E-01 | 6.2513E-01 | -6.3569E+00 | 2.5668E+01 | -6.5289E+01 | 8.7135E+01 | -4.4184E+01 |
| 5 | -48.494 | -9.6327E-02 | -9.2262E-01 | 3.3913E+00 | -8.7653E+00 | 1.2365E+01 | -7.0062E+00 | 1.0664E+00 |
| 6 | 0.11219 | 5.4399E-01 | -2.578E+00 | 8.7026E+00 | -1.8769E+01 | 2.877E+01 | -2.4759E+01 | 8.7402E+00 |
| 7 | -6.1301 | -9.7256E-01 | 2.7659E+00 | -6.375E+00 | 9.7826E+00 | -8.3215E+00 | 3.5985E+00 | -6.2474E-01 |
| 8 | -0.7029 | -5.8326E-01 | 5.7715E-01 | -4.0796E-01 | 1.8578E-01 | -5.1432E-02 | 7.8871E-03 | -5.1549E-04 |
| 9 | -5.2049 | -2.3673E-01 | 2.0545E-01 | -1.2917E-01 | 5.1537E-02 | -1.2748E-02 | 1.7819E-03 | -1.064E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.41 | mm | 0.00964 | printed | TABLE-US-00032 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.67 | mm | 0.0294 | printed | TABLE-US-00032 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.52 | mm | 0.0762 | printed | TABLE-US-00032 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.06 | mm | 0.0245 | printed | TABLE-US-00032 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.47 | mm | 0.0358 | printed | TABLE-US-00032 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
