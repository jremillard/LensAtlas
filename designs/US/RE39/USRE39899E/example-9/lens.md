# Zoom lens, 9 elements, 3.281 to 9.5 mm, f/2.03 to 2.98

- lens: USRE39899E/example-9
- source: USRE39899E
- example: Example 9, TABLE-US-00017 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.281 to 9.5
- f_number: 2.03 to 2.98
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 9 elements and 2
aspheric surfaces. The focal length is 3.281 to 9.5 mm at f/2.03 to 2.98. The table gives 3
positions.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d9 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.281 | 2.03 | not given | 0.5 | 6.03 | 3.91 | 0.64 | 2.983934 |
| 2 | 5.633 | 2.41 | not given | 3.55 | 2.99 | 2.44 | 1.59 | 3.500311 |
| 3 | 9.5 | 2.98 | not given | 5.78 | 0.75 | 0.68 | 2.27 | 4.598175 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.782 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 11.125 | 2.64 | 1.6968 / 55.53 | element 2 |
| 3 | 73.145 | d3 | air |  |
| 4 | 16.578 | 0.6 | 1.84666 / 23.78 | element 3 |
| 5 | 3.821 | 2.97 | air |  |
| 6 | -16.432 | 0.47 | 1.58913 / 61.14 | element 4 |
| 7 | 4.721 | 2.5 | 1.84666 / 23.78 | element 5 |
| 8 | 36.357 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 6.997 | 2.32 | 1.58913 / 61.3 | element 6, asphere |
| 11 | -13.157 | 0.1 | air |  |
| 12 | 5.948 | 2.5 | 1.7725 / 49.6 | element 7 |
| 13 | -9.882 | 0.45 | 1.80518 / 25.42 | element 8 |
| 14 | 3.525 | d14 | air |  |
| 15 | 6.328 | 2.5 | 1.58913 / 61.3 | element 9, asphere |
| 16 | -18.262 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -6.74025E-04 | -3.39527E-05 | 6.1749E-06 | -3.69154E-07 |
| 15 | 0 | -1.22978E-03 | 2.57259E-04 | -5.94053E-05 | 5.10256E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.281 | mm | 0.0131 | printed | TABLE-US-00017 or the text next to it |
| f_2 | focal length | position 2 | 5.633 | mm | 0.0225 | printed | TABLE-US-00017 or the text next to it |
| f_3 | focal length | position 3 | 9.5 | mm | 0.051 | printed | TABLE-US-00017 or the text next to it |

## Printed but not compared

- Image height 2 mm at position 1: no field angle is given for it.
- Image height 2 mm at position 2: no field angle is given for it.
- Image height 2 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
