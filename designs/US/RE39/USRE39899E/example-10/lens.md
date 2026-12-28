# Zoom lens, 10 elements, 3.634 to 10.687 mm, f/2.03 to 2.86

- lens: USRE39899E/example-10
- source: USRE39899E
- example: Example 10, TABLE-US-00019 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.634 to 10.687
- f_number: 2.03 to 2.86
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image pickup system". It has 10 elements and 2
aspheric surfaces. The focal length is 3.634 to 10.687 mm at f/2.03 to 2.86. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d11 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 3.634 | 2.03 | not given | 0.56 | 6.89 | 4.43 | 1.66 | 4.058543 |
| 2 | 6.338 | 2.36 | not given | 4.1 | 3.35 | 2.65 | 2.46 | 5.029425 |
| 3 | 10.687 | 2.86 | not given | 6.61 | 0.84 | 0.76 | 2.7 | 6.694912 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.537 | 0.84 | 1.84666 / 23.78 | element 1 |
| 2 | 17.128 | 1.92 | 1.7725 / 49.6 | element 2 |
| 3 | 41.101 | 0.11 | air |  |
| 4 | 17.177 | 2.25 | 1.60311 / 60.64 | element 3 |
| 5 | 64.686 | d5 | air |  |
| 6 | 21.366 | 0.56 | 1.8061 / 40.92 | element 4 |
| 7 | 4.013 | 2.78 | air |  |
| 8 | -19.517 | 0.53 | 1.59551 / 39.24 | element 5 |
| 9 | 4.45 | 2.1 | 1.80518 / 25.42 | element 6 |
| 10 | 34.83 | d10 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | 11.333 | 2.15 | 1.58913 / 61.3 | element 7, asphere |
| 13 | -15.421 | 0.11 | air |  |
| 14 | 6.624 | 2.81 | 1.7725 / 49.6 | element 8 |
| 15 | -9.336 | 0.51 | 1.74077 / 27.79 | element 9 |
| 16 | 4.319 | d16 | air |  |
| 17 | 8.127 | 2.81 | 1.58913 / 61.3 | element 10, asphere |
| 18 | -13.55 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -2.7229E-04 | -2.67214E-05 | 3.52082E-06 | -1.72643E-07 |
| 17 | 0 | -6.98015E-04 | 8.08033E-05 | -1.17442E-05 | 6.68163E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.634 | mm | 0.0145 | printed | TABLE-US-00019 or the text next to it |
| f_2 | focal length | position 2 | 6.338 | mm | 0.0254 | printed | TABLE-US-00019 or the text next to it |
| f_3 | focal length | position 3 | 10.687 | mm | 0.0427 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Image height 2.25 mm at position 1: no field angle is given for it.
- Image height 2.25 mm at position 2: no field angle is given for it.
- Image height 2.25 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
