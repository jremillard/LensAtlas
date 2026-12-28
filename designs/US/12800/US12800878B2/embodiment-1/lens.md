# Wide-angle lens, 7 elements, 4.38 mm, f/2.8

- lens: US12800878B2/embodiment-1
- source: US12800878B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.38
- f_number: 2.8
- half_field_deg: 90
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and imaging apparatus
having the same". It has 7 elements and 4 aspheric surfaces. The focal length is 4.38 mm at f/2.8,
with a half field of 90 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 90 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.64 | 1 | 1.703 / 52.4 | element 1 |
| 2 | 12.2 | 0.67 | air |  |
| 3 | 4.86 | 1.87 | 1.583 / 59.5 | element 2, asphere |
| 4 | 2.44 | 3.13 | air | asphere |
| 5 | -5.08 | 3.11 | 1.595 / 67.7 | element 3 |
| 6 | -7.5 | 0.2 | air |  |
| 7 | 8.2 | 1.56 | 1.583 / 59.4 | element 4 |
| 8 | -13.98 | 0.7 | air |  |
| 9 | infinity | 1.12 | air | stop |
| 10 | 11.26 | 3.75 | 1.603 / 65.4 | element 5 |
| 11 | -3.4 | 0.6 | 1.785 / 25.7 | element 6 |
| 12 | -12.99 | 2.27 | air |  |
| 13 | 9.44 | 2.58 | 1.583 / 59.5 | element 7, asphere |
| 14 | -1697.27 | 0.7 | air | asphere |
| 15 | infinity | 0.9 | 1.56 / 56 |  |
| 16 | infinity | 0.85 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | -0.4499 | 5.138E-03 | -1.389E-03 | 2.223E-04 | -3.24E-05 | 3.183E-06 | -1.933E-07 | 7.002E-09 |
| 4 | -0.8597 | 1.547E-02 | -5.648E-03 | 1.575E-03 | -4.61E-04 | 1.122E-04 | -1.915E-05 | 2.114E-06 |
| 13 | 0 | 6.276E-03 | -3.28E-03 | 9.788E-04 | -2.079E-04 | 3.009E-05 | -2.816E-06 | 1.613E-07 |
| 14 | 0 | 2.784E-02 | -1.002E-02 | 2.165E-03 | -3.424E-04 | 3.84E-05 | -2.873E-06 | 1.34E-07 |

| surface | A18 | A20 |
|---|---|---|
| 3 | -1.39E-10 | 1.165E-12 |
| 4 | -1.361E-07 | 3.895E-09 |
| 13 | -5.13E-09 | 6.926E-11 |
| 14 | -3.504E-09 | 3.913E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.38 | mm | 0.0175 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -35.47 | mm | 0.284 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -50.57 | mm | 0.405 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
