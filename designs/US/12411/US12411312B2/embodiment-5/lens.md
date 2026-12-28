# Infrared lens, 2 elements, 0.6 mm, f/1.45

- lens: US12411312B2/embodiment-5
- source: US12411312B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: infrared lens
- elements: 2
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 0.6
- f_number: 1.45
- half_field_deg: 30.5
- wavelength_um: 0.94
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system and time of
flight sensing module". It has 2 elements and 4 aspheric surfaces. The focal length is 0.6 mm at
f/1.45, with a half field of 30.5 degrees.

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
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop |
| 2 | 0.259 | 0.208 | 1.641 / 19.452 | element 1, asphere |
| 3 | 0.3755 | 0.095 | air | asphere |
| 4 | infinity | 0.03 | air |  |
| 5 | 1.9228 | 0.197 | 1.655 / 18.4 | element 2, asphere |
| 6 | -1.285 | 0.233 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.39715 | 5.15938E+00 | 1.2878E+03 | -1.60422E+05 | 1.25021E+07 | -6.09499E+08 | 1.90982E+10 | -3.80944E+11 |
| 3 | -1.52259 | 7.09038E+01 | -2.87711E+04 | 8.32732E+06 | -1.44816E+09 | 1.60223E+11 | -1.14968E+13 | 5.32278E+14 |
| 5 | -52.1809 | -5.31128E+01 | 1.88157E+04 | -4.21743E+06 | 5.73931E+08 | -5.06221E+10 | 2.97254E+12 | -1.16899E+14 |
| 6 | -25.2039 | 1.86632E+00 | -6.24199E+02 | 5.85432E+04 | -4.01487E+06 | 1.75395E+08 | -5.00558E+09 | 9.3924E+10 |

| surface | A18 | A20 | A22 | A24 |
|---|---|---|---|---|
| 2 | 4.63087E+12 | -3.0781E+13 | 8.38553E+13 | 0 |
| 3 | -1.53094E+16 | 2.48172E+17 | -1.72632E+18 | 0 |
| 5 | 3.02993E+15 | -4.94165E+16 | 4.56648E+17 | -1.80852E+18 |
| 6 | -1.14123E+12 | 8.54961E+12 | -3.52438E+13 | 5.89442E+13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 0.77 | mm | 0.00616 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.21 | mm | 0.00968 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
