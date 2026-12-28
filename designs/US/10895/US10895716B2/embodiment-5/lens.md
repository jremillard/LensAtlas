# Infrared lens, 7 elements, 6 mm, f/2.13

- lens: US10895716B2/embodiment-5
- source: US10895716B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 7
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: 2.13
- half_field_deg: 22.8
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Electronic device". It has 7
elements and 12 aspheric surfaces. The focal length is 6 mm at f/2.13, with a half field of 22.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.704 | air | stop |
| 2 | 1.656 | 1.132 | 1.536 / 56.1 | element 1, asphere |
| 3 | -14.085 | 0.063 | air | asphere |
| 4 | -12.231 | 0.221 | 1.641 / 19.4 | element 2, asphere |
| 5 | 4.666 | 0.43 | air | asphere |
| 6 | -200 | 0.317 | 1.564 / 30.2 | element 3, asphere |
| 7 | 9.366 | 0.122 | air | asphere |
| 8 | infinity | 0.233 | air |  |
| 9 | -35.642 | 0.261 | 1.641 / 19.4 | element 4, asphere |
| 10 | 200 | 0.037 | 1.537 / 43.9 | element 5, asphere |
| 11 | -7.411 | 0.331 | 1.594 / 26 | element 6, asphere |
| 12 | -10.234 | 1.346 | air | asphere |
| 13 | -3.981 | 0.417 | 1.641 / 19.4 | element 7, asphere |
| 14 | 47.355 | 0.28 | air | asphere |
| 15 | infinity | 0.21 | 1.508 / 64.2 |  |
| 16 | infinity | 0.318 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.15023 | 1.4292E-03 | -2.0639E-04 | 7.2692E-04 | -2.2495E-03 | 2.0353E-03 | -6.7187E-04 | 0 |
| 3 | -66.968 | 1.3512E-04 | 6.9287E-02 | -1.134E-01 | 7.6176E-02 | -2.4648E-02 | 3.2459E-03 | 0 |
| 4 | 80.527 | 5.9041E-02 | 1.2622E-01 | -2.0185E-01 | 1.001E-01 | -1.196E-02 | -1.2427E-03 | 0 |
| 5 | 4.7208 | 7.9406E-02 | 1.4861E-01 | -1.2427E-01 | 6.8632E-02 | -8.3366E-02 | 5.4755E-02 | 0 |
| 6 | -40.405 | -6.4832E-02 | 2.9134E-01 | -2.0304E-01 | 1.6803E-02 | 3.7558E-02 | -1.8025E-02 | 0 |
| 7 | -58.976 | -1.6273E-01 | 3.2625E-01 | -2.9895E-01 | 1.5276E-01 | -1.1819E-01 | 4.2151E-02 | 0 |
| 9 | -45.176 | -1.9796E-01 | 1.0498E-01 | 1.7018E-02 | -9.167E-02 | -1.198E-01 | 9.9551E-02 | 0 |
| 10 | -99 | -1.4148E-01 | 9.1416E-02 | 1.0549E+00 | -2.43E+00 | 2.0444E+00 | -7.5339E-01 | 1.0241E-01 |
| 11 | 33.816 | 1.3894E-01 | 4.8301E-01 | -1.7127E+00 | 1.744E+00 | -6.7223E-01 | 6.6647E-02 | 0 |
| 12 | 12.901 | -4.1665E-02 | 3.4795E-02 | -6.721E-02 | 3.3697E-02 | 2.1995E-02 | -2.2948E-02 | 5.4037E-03 |
| 13 | -68.711 | -2.6122E-01 | 3.8392E-01 | -4.1668E-01 | 3.114E-01 | -1.5516E-01 | 4.9706E-02 | -9.7102E-03 |
| 14 | 99 | -1.731E-01 | 2.0356E-01 | -1.7348E-01 | 9.9464E-02 | -3.841E-02 | 9.7855E-03 | -1.5826E-03 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 1.048E-03 | -4.7849E-05 |
| 14 | 1.4828E-04 | -6.1288E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.84 | mm | 0.0227 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.24 | mm | 0.0419 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -15.84 | mm | 0.127 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -47.16 | mm | 0.377 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -47.32 | mm | 0.379 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.71 | mm | 0.0457 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
