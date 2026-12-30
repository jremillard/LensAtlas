# Zoom lens, 13 elements, 4.4 to 22 mm, f/2.85 to 4.5

- lens: US6867925B1/example-2
- source: US6867925B1
- example: Example 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 22
- f_number: 2.85 to 4.5
- half_field_deg: 40 to 9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 13 elements and one aspheric
surface. The focal length is 4.4 to 22 mm at f/2.85 to 4.5, with a half field of 40 to 9 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d25 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 4.4 | 2.85 | 40 | 0.5 | 33.49 | 4.85 | 0.001692 |
| 2 | 9.8 | 3.3 | 20 | 8.59 | 13.35 | 9.82 | -0.002005 |
| 3 | 22 | 4.5 | 9 | 19.44 | 3.5 | 17.24 | 0.003432 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.927 | 1 | 1.80518 / 25.4 | element 1 |
| 2 | 37.067 | 3 | 1.6968 / 55.5 | element 2 |
| 3 | 161.173 | 0.2 | air |  |
| 4 | 34.082 | 1.8 | 1.60311 / 60.7 | element 3 |
| 5 | 63.182 | d5 | air |  |
| 6 | 21.883 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 7.635 | 3.2 | air |  |
| 8 | 45.221 | 0.6 | 1.713 / 53.9 | element 5 |
| 9 | 11.099 | 2 | air |  |
| 10 | -87.468 | 0.6 | 1.713 / 53.9 | element 6 |
| 11 | 27.653 | 1.5 | air |  |
| 12 | 16.558 | 2 | 1.84666 / 23.8 | element 7 |
| 13 | 72.202 | d13 | air |  |
| 14 | infinity | 0 | air | stop |
| 15 | 15.448 | 2.5 | 1.6935 / 53.2 | element 8 |
| 16 | -34.64 | 0.2 | air | asphere |
| 17 | 12.383 | 3.5 | 1.6968 / 55.5 | element 9 |
| 18 | -13.565 | 0.6 | 1.834 / 37.2 | element 10 |
| 19 | 12.28 | 1.5 | air |  |
| 20 | 30.7 | 1 | 1.80518 / 25.4 | element 11 |
| 21 | 11.175 | 1 | air |  |
| 22 | 64.039 | 2 | 1.48749 / 70.2 | element 12 |
| 23 | -13.726 | 3.5 | air |  |
| 24 | 23.153 | 1.8 | 1.48749 / 70.2 | element 13 |
| 25 | -67.425 | d25 | air |  |
| 26 | infinity | 1.75 | 1.5488 / 67 |  |
| 27 | infinity | 0.2 | air |  |
| 28 | infinity | 1.75 | 1.51633 / 64.1 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | -7.7844 | 3.28E-05 | 5.8796E-07 | -3.23E-08 | 3.9422E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_2 | focal length | position 2 | 9.8 | mm | 0.051 | printed | lens table of Example 2 in text.md |
| f_3 | focal length | position 3 | 22 | mm | 0.088 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text puts the diaphragm between the second and the third lens group and prints its open
  diameters, 5.1, 5.1 and 5.9 mm, but not its place. It is put directly in front of the third group.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
