# Infrared lens, 5 elements, 5.31 mm, f/1.3

- lens: US9488807B2/embodiment-6
- source: US9488807B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.31
- f_number: 1.3
- half_field_deg: 30.8
- wavelength_um: 0.85
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 5.31 mm at f/1.3, with a half field of 30.8 degrees.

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
- Half field: 30.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8 | air | stop |
| 2 | 2.527 | 1.731 | 1.537 / 55.9 | element 1, asphere |
| 3 | 4.74 | 0.432 | air | asphere |
| 4 | 2.13 | 0.391 | 1.62 / 23.5 | element 2, asphere |
| 5 | 2.218 | 0.464 | air | asphere |
| 6 | 30.37 | 0.895 | 1.527 / 55.7 | element 3, asphere |
| 7 | 6.032 | 0.078 | air | asphere |
| 8 | 3.904 | 0.994 | 1.527 / 55.7 | element 4, asphere |
| 9 | -1.988 | 0.265 | air | asphere |
| 10 | -3.234 | 0.35 | 1.527 / 55.7 | element 5, asphere |
| 11 | 2.417 | 0.5 | air | asphere |
| 12 | infinity | 0.4 | 1.51 / 64.2 |  |
| 13 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.2616 | 2.1288E-02 | -6.2605E-04 | -1.3207E-03 | 8.7225E-04 | -2.7538E-04 | 4.4241E-05 | -3.1258E-06 |
| 3 | 2.3877 | -2.5826E-02 | 3.1814E-04 | 4.3742E-04 | -6.6642E-04 | 2.3686E-04 | -3.7273E-05 | 2.1967E-06 |
| 4 | -4.621 | 8.9361E-03 | -1.0458E-02 | -1.2583E-02 | 4.5993E-03 | 3.4915E-04 | -2.4446E-04 | 1.8305E-05 |
| 5 | -4.8931 | 3.5778E-02 | -2.2713E-02 | 5.2373E-03 | -9.7631E-03 | 8.7511E-03 | -3.0185E-03 | 3.9506E-04 |
| 6 | -90 | -6.4857E-03 | -1.2116E-02 | 3.6923E-02 | -3.5593E-02 | 1.8411E-02 | -5.0826E-03 | 5.793E-04 |
| 7 | 10.015 | -6.0223E-02 | -1.0609E-02 | -7.7909E-03 | 1.2615E-02 | -5.4888E-03 | 1.0475E-03 | -8.329E-05 |
| 8 | -79.487 | 1.0593E-01 | -1.5454E-01 | 1.2604E-01 | -8.0782E-02 | 3.26E-02 | -7.2817E-03 | 6.7758E-04 |
| 9 | -16.385 | 1.8302E-03 | 5.7251E-02 | -4.7779E-02 | 1.7779E-02 | -3.6926E-03 | 4.1566E-04 | -1.9508E-05 |
| 10 | -82.048 | -7.8955E-02 | 2.6397E-02 | -4.0048E-03 | 3.0647E-04 | -2.4941E-05 | 5.4479E-06 | -4.382E-07 |
| 11 | -0.27271 | -1.3075E-01 | 4.3029E-02 | -1.1527E-02 | 1.9148E-03 | -1.8179E-04 | 8.3117E-06 | -1.3315E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.31 | mm | 0.0212 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.92 | mm | 0.0634 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 32.14 | mm | 0.257 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -14.46 | mm | 0.116 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.57 | mm | 0.0206 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
