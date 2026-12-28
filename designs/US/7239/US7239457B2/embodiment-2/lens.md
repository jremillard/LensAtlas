# Wide-angle lens, 6 elements, 3.5 mm, f/2.8

- lens: US7239457B2/embodiment-2
- source: US7239457B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- f_number: 2.8
- half_field_deg: 48.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Eastman Kodak Company from the patent "Wide angle lens system and camera". It
has 6 elements and 2 aspheric surfaces. The focal length is 3.5 mm at f/2.8, with a half field of
48.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 48.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 1.1 | 1.768 / 49.2 | element 1 |
| 2 | 3.74 | 2.6 | air | asphere |
| 3 | infinity | 6.2 | 1.7521 / 25.1 |  |
| 4 | infinity | 0.45 | air |  |
| 5 | 14.1 | 2 | 1.8467 / 23.8 | element 2 |
| 6 | -67.8 | 2.5 | air |  |
| 7 | infinity | 0.55 | air | stop in the patent, stop |
| 8 | 11.81 | 3 | 1.7292 / 54.7 | 7 in the patent, element 3 |
| 9 | -4.04 | 0.85 | 1.8052 / 25.5 | 8 in the patent, element 4 |
| 10 | -17.93 | 3.9 | air | 9 in the patent |
| 11 | 25.39 | 2.5 | 1.64 / 60.2 | 10 in the patent, element 5 |
| 12 | -6 | 0.9 | 1.7308 / 40.5 | 11 in the patent, element 6 |
| 13 | -9.533 | 1.5 | air | 12 in the patent, asphere |
| 14 | infinity | 1.5 | 1.5168 / 64.2 | 13 in the patent |
| 15 | infinity | 1.406328 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -1.56 | 1.514E-03 | -1.7609E-06 | -6.5764E-07 | 3.1315E-08 |
| 13 | 0 | 1.791E-03 | 5E-06 | 1.5E-06 | -2.5109E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces.
