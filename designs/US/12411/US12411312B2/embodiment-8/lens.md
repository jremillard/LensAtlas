# Infrared lens, 2 elements, 0.44 mm, f/1.3

- lens: US12411312B2/embodiment-8
- source: US12411312B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: infrared lens
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.44
- f_number: 1.3
- half_field_deg: 39
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system and time of
flight sensing module". It has 2 elements and 4 aspheric surfaces. The focal length is 0.44 mm at
f/1.3, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.018 | air | stop |
| 2 | 1.0307 | 0.307 | 1.634 / 20.4 | element 1, asphere |
| 3 | -0.2496 | -0.073 | air | asphere |
| 4 | infinity | 0.137 | air |  |
| 5 | -0.1692 | 0.18 | 1.634 / 20.4 | element 2, asphere |
| 6 | -0.209 | 0.316 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.18827 | -3.0645E+01 | 3.44554E+03 | -2.59503E+05 | 1.02321E+07 | -2.09251E+08 | 1.73138E+09 | 0 |
| 3 | -1.1707 | 4.74753E+00 | -2.37851E+02 | 3.91101E+03 | -2.08278E+04 | 3.60129E+04 | -9.89319E+04 | 0 |
| 5 | -1.96134 | -1.4342E+01 | 4.72978E+02 | -1.75442E+04 | 7.85398E+05 | -1.77905E+07 | 2.16179E+08 | -1.39017E+09 |
| 6 | -7.39813 | -6.8408E+01 | 3.259E+03 | -1.18639E+05 | 3.16802E+06 | -5.93494E+07 | 7.63835E+08 | -6.40382E+09 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 5 | 3.75209E+09 | 0 |
| 6 | 3.12812E+10 | -6.70174E+10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.44 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.35 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.85 | mm | 0.0148 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
