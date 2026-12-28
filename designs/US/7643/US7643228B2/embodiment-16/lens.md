# Wide-angle lens, 16 elements, 14.36 mm, f/2.89

- lens: US7643228B2/embodiment-16
- source: US7643228B2
- example: Numerical Embodiment 16, TABLE-US-00022 in text.md
- type: wide-angle lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14.36
- f_number: 2.89
- half_field_deg: 56.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Canon Kabushiki Kaisha from the patent "Optical system and optical apparatus
including optical system". It has 16 elements and one aspheric surface. The focal length is 14.36 mm
at f/2.89, with a half field of 56.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 56.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.138 | 3.41 | 1.78 / 50 | element 1 |
| 2 | 29.278 | 11.39 | air |  |
| 3 | 61.436 | 7.51 | 1.6762 / 55.7 | element 2, asphere |
| 4 | 69.309 | 0.15 | air |  |
| 5 | 38.853 | 1.8 | 1.78 / 50 | element 3 |
| 6 | 16.626 | 8.21 | air |  |
| 7 | 85.187 | 1.8 | 1.7968 / 48.1 | element 4 |
| 8 | 19.176 | 10.53 | air |  |
| 9 | 39.587 | 2 | 1.8027 / 47.5 | element 5 |
| 10 | 16.153 | 7 | 1.714 / 27.8 | element 6 |
| 11 | -212.616 | 2.56 | air |  |
| 12 | 92.281 | 8.41 | 1.487 / 70.4 | element 7 |
| 13 | -13.937 | 1.2 | 1.85 / 23 | element 8 |
| 14 | -18.436 | 4.5 | air |  |
| 15 | -22.393 | 1.2 | 1.885 / 41 | element 9 |
| 16 | -48.515 | 1 | air |  |
| 17 | infinity | 1 | air | stop |
| 18 | 32.978 | 9.68 | 1.8024 / 24.3 | element 10 |
| 19 | -20.944 | 1.5 | 1.8664 / 29.1 | element 11 |
| 20 | 38.45 | 0.92 | air |  |
| 21 | -280.973 | 1.2 | 1.923 / 20.8 | element 12 |
| 22 | 22.614 | 0.77 | 1.6356 / 22.7 | element 13 |
| 23 | 48.384 | 0.05 | 1.5425 / 29 | element 14 |
| 24 | 29.175 | 3.89 | 1.487 / 70.4 | element 15 |
| 25 | -22.037 | 0.2 | air |  |
| 26 | 56.727 | 4.65 | 1.6236 / 60 | element 16 |
| 27 | -33.222 | 38.470974 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.5524E-06 | 1.0025E-09 | -4.2264E-12 | 8.3574E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.36 | mm | 0.0574 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
