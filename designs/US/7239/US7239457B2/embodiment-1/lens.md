# Camera lens, 5 elements, 3.88 mm, f/2.4

- lens: US7239457B2/embodiment-1
- source: US7239457B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.4
- half_field_deg: 44.7
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Eastman Kodak Company from the patent "Wide angle lens system and camera". It has 5
elements and 2 aspheric surfaces. The focal length is 3.88 mm at f/2.4, with a half field of 44.7
degrees.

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
- Half field: 44.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 300 | 0.8 | 1.768 / 49.2 | element 1 |
| 2 | 3.777 | 2.9 | air | asphere |
| 3 | infinity | 6.2 | 1.7174 / 29.5 |  |
| 4 | infinity | 0.45 | air |  |
| 5 | 11.5 | 1.8 | 1.7408 / 27.8 | element 2 |
| 6 | -32.53 | 2.5 | air |  |
| 7 | infinity | 0.5 | air | stop in the patent, stop |
| 8 | 13.88 | 3 | 1.7292 / 54.7 | 7 in the patent, element 3 |
| 9 | -3.76 | 0.75 | 1.8052 / 25.5 | 8 in the patent, element 4 |
| 10 | -20.52 | 4.39 | air | 9 in the patent |
| 11 | 41.95 | 2.5 | 1.5891 / 61.3 | 10 in the patent, element 5 |
| 12 | -10 | 1.5 | air | 11 in the patent, asphere |
| 13 | infinity | 1.5 | 1.5168 / 64.2 | 12 in the patent |
| 14 | infinity | 1.622387 | air | 13 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.76 | -2.48E-04 | 2.7012E-05 | -8.5921E-07 | 2.2143E-09 |
| 12 | 0 | 2.162E-03 | -3.3166E-05 | 4.5364E-06 | -7.5193E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, number of
  surfaces.
