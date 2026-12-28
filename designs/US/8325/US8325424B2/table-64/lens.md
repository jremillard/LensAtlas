# Zoom lens, 8 elements, 5.146 to 29.084 mm, f/3.29 to 5.64

- lens: US8325424B2/table-64
- source: US8325424B2
- example: Table 64, TABLE-US-00064 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.146 to 29.084
- f_number: 3.29 to 5.64
- half_field_deg: 39.65 to 7.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 8 elements and 5 aspheric surfaces. The focal length is 5.146 to 29.084 mm at f/3.29 to 5.64,
with a half field of 39.65 to 7.56 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d7 | d13 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.1464 | 3.28775 | 39.6477 | 0.5 | 13.9284 | 2.0462 | 5.5422 | 0.516964 |
| 2 | 12.2483 | 4.20162 | 17.0627 | 6.6381 | 5.0648 | 6.3703 | 6.0491 | 0.483682 |
| 3 | 29.0845 | 5.63938 | 7.5618 | 14.1989 | 1.45 | 13.8354 | 2.5664 | 0.485579 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.95375 | 0.7 | 2.0017 / 20.6 | element 1 |
| 2 | 22.80973 | 2.8 | 1.72916 / 54.7 | element 2 |
| 3 | -69.31601 | d3 | air | asphere |
| 4 | -22.01499 | 0.9 | 1.85976 / 40.6 | element 3, asphere |
| 5 | 5.75371 | 0.8686 | air | asphere |
| 6 | 7.34911 | 1.75 | 1.94595 / 18 | element 4 |
| 7 | 15.39695 | d7 | air |  |
| 8 | infinity | 0 | air | stop |
| 9 | 4.45399 | 2.1 | 1.8528 / 39 | element 5, asphere |
| 10 | -17.72421 | 0.7 | 1.84666 / 23.8 | element 6 |
| 11 | 3.85579 | 0.65 | air |  |
| 12 | 36.52641 | 1.65 | 1.883 / 40.8 | element 7 |
| 13 | -13.24632 | d13 | air |  |
| 14 | -56.84676 | 1.75 | 1.7725 / 49.6 | element 8, asphere |
| 15 | -11.4937 | d15 | air |  |
| 16 | infinity | 1 | 1.5168 / 64.2 |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 1.08559E-05 | 4.56266E-08 | -9.75382E-10 | 6.49788E-12 |
| 4 | 0 | 2.90363E-04 | -3.2213E-06 | 1.76877E-08 | -1.63471E-11 |
| 5 | -4.05487 | 2.40019E-03 | -5.4118E-05 | 1.54831E-06 | -1.96087E-08 |
| 9 | -0.325149 | -2.33992E-04 | -6.33264E-06 | 1.49061E-06 | 2.49143E-07 |
| 14 | 0 | -9.21462E-05 | 1.85796E-05 | -9.58669E-07 | 1.85225E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.1464 | mm | 0.0206 | printed | TABLE-US-00064 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.51712 | mm | 0.006 | printed | TABLE-US-00064 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.6477 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00064 or the text next to it |
| f_2 | focal length | position 2 | 12.2483 | mm | 0.049 | printed | TABLE-US-00064 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.48392 | mm | 0.00612 | printed | TABLE-US-00064 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 17.0627 deg, position 2 | 3.83 | mm | 0.0766 | printed | TABLE-US-00064 or the text next to it |
| f_3 | focal length | position 3 | 29.0845 | mm | 0.116 | printed | TABLE-US-00064 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.48597 | mm | 0.0145 | printed | TABLE-US-00064 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.5618 deg, position 3 | 3.83 | mm | 0.0766 | printed | TABLE-US-00064 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
