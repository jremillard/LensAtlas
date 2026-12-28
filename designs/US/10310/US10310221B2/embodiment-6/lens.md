# Infrared lens, 4 elements, 1.39 mm, f/2.25

- lens: US10310221B2/embodiment-6
- source: US10310221B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: infrared lens
- elements: 4
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.39
- f_number: 2.25
- half_field_deg: 65
- wavelength_um: 0.855
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.39 mm at f/2.25, with a half field of 65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.855 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 65.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.46 | 0.55 | 1.537 / 55.9 | element 1, asphere |
| 2 | 1.875 | 0.922 | air | asphere |
| 3 | infinity | 0.1 | air | stop |
| 4 | 1.765 | 0.817 | 1.537 / 55.9 | element 2, asphere |
| 5 | -1.395 | 0.357 | air | asphere |
| 6 | -1.046 | 0.471 | 1.527 / 55.7 | element 3, asphere |
| 7 | -1.045 | 0.074 | air | asphere |
| 8 | 1.195 | 0.42 | 1.619 / 23.3 | element 4, asphere |
| 9 | 1.181 | 0.3 | air | asphere |
| 10 | infinity | 0.7 | 1.51 / 64.2 |  |
| 11 | infinity | 0.262 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -72.668 | 2.1975E-01 | -2.4431E-01 | 1.8195E-01 | -1.0751E-01 | 3.6727E-02 | -5.0906E-03 |
| 2 | -44.156 | 9.8144E-01 | -2.3159E+00 | 4.2399E+00 | -6.018E+00 | 4.8819E+00 | -1.6126E+00 |
| 4 | -33.839 | 5.3492E-01 | -2.9867E+00 | 9.3755E+00 | -1.9186E+01 | 1.6183E+01 | 3.234E+00 |
| 5 | 0.54861 | 1.8092E-01 | -4.8245E-01 | -1.3473E-02 | 1.5793E-01 | 1.7362E-02 | 7.4138E-02 |
| 6 | -0.85087 | 9.1549E-01 | -1.6999E+00 | 3.0342E+00 | -5.0798E+00 | 5.3801E+00 | -2.2292E+00 |
| 7 | -0.62538 | 1.5426E-01 | -1.9343E-02 | 1.1771E+00 | -2.8298E+00 | 2.9997E+00 | -1.1349E+00 |
| 8 | -4.4639 | -2.4577E-01 | -1.2083E-01 | 1.0507E-01 | -2.1117E-01 | 3.2619E-01 | -1.3536E-01 |
| 9 | -0.616 | -2.0505E-01 | -1.3377E-01 | 2.0359E-01 | -1.2457E-01 | 3.787E-02 | -4.9277E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.39 | mm | 0.006 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.24 | mm | 0.0259 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.7 | mm | 0.102 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 15.58 | mm | 0.125 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
