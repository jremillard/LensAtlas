# Infrared lens, 4 elements, 5.16 mm, f/2.04

- lens: US12271053B2/embodiment-3
- source: US12271053B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 5.16
- f_number: 2.04
- half_field_deg: 31.6
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical system,
image capturing unit and electronic device". It has 4 elements and 4 aspheric surfaces. The focal
length is 5.16 mm at f/2.04, with a half field of 31.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.94 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.0077 | 0.7 | 1.508 / 64.2 | element 1 |
| 2 | 2.8716 | 0.554 | air |  |
| 3 | 2.9868 | 1.429 | 1.787 / 46.6 | element 2 |
| 4 | 39.6058 | 0.228 | air |  |
| 5 | infinity | 1.276 | air | stop |
| 6 | -3.4917 | 2.314 | 1.535 / 56 | element 3, asphere |
| 7 | -1.3621 | 0.418 | air | asphere |
| 8 | infinity | -0.368 | air |  |
| 9 | 3.4051 | 0.666 | 1.634 / 20.4 | element 4, asphere |
| 10 | 1.4518 | 1 | air | asphere |
| 11 | infinity | 0.7 | 1.508 / 64.2 |  |
| 12 | infinity | 1.523 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 2.6862 | -6.01982342E-03 | -7.76549868E-03 | 2.59792479E-03 | -4.96877501E-04 |
| 7 | -3.79178 | -4.39902314E-02 | 1.03397543E-02 | -2.03696189E-03 | 1.74659109E-04 |
| 9 | -16.8719 | -9.07710034E-03 | 2.23083866E-03 | -2.5174074E-04 | 1.34331896E-05 |
| 10 | -6.60047 | -1.71422336E-02 | 3.02282724E-03 | -3.41524099E-04 | 1.74883312E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.16 | mm | 0.0206 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.01 | mm | 0.0561 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.03 | mm | 0.0322 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.03 | mm | 0.0242 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
