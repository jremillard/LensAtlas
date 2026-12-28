# Zoom lens, 16 elements, 5.82 to 44.23 mm, f/2.49 to 3.77

- lens: US7199940B2/example-11
- source: US7199940B2
- example: Example 11, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.82 to 44.23
- f_number: 2.49 to 3.77
- half_field_deg: 32.34 to 4.55
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 16 elements and 2
aspheric surfaces. The focal length is 5.82 to 44.23 mm at f/2.49 to 3.77, with a half field of
32.34 to 4.55 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d20 | d25 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.82 | 2.49 | 32.34 | 1.6 | 20.5326 | 6.5 | 4.0651 | 1.330036 |
| 2 | 16 | 2.99 | 12.515 | 11.1393 | 9.0517 | 2.2817 | 12.5666 | 1.329954 |
| 3 | 30 | 3.17 | 6.725 | 17.4393 | 5.9063 | 2.0773 | 15.0321 | 1.32972 |
| 4 | 44.23 | 3.77 | 4.55 | 18.0958 | 2.5118 | 1.7158 | 22.5666 | 1.329202 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.6044 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 23 | 5.3 | 1.713 / 53.85 | element 2 |
| 3 | 100.9202 | 0.1 | air |  |
| 4 | 23.4629 | 3.65 | 1.49782 / 82.52 | element 3 |
| 5 | 59.8785 | d5 | air |  |
| 6 | 88.5329 | 0.13 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 39.6571 | 1.1 | 1.83481 / 42.72 | element 5 |
| 8 | 7.5344 | 3.45 | air |  |
| 9 | -15.0929 | 2.25 | 1.717 / 47.93 | element 6 |
| 10 | 9.9592 | 2.8 | 1.84666 / 23.78 | element 7 |
| 11 | -28.7399 | 0.95 | air |  |
| 12 | -8.4622 | 1.2 | 1.713 / 53.85 | element 8 |
| 13 | -17.6123 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 15.0669 | 0.9 | 1.8061 / 40.94 | element 9 |
| 16 | 9.1457 | 3.2 | 1.49782 / 82.52 | element 10 |
| 17 | -49.8115 | 0.55 | air |  |
| 18 | 18.791 | 2 | 1.48749 / 70.24 | element 11 |
| 19 | -43.4181 | 0.9 | 1.56384 / 60.69 | element 12 |
| 20 | 50 | d20 | air |  |
| 21 | 19.7825 | 2.5 | 1.58913 / 61.24 | element 13, asphere |
| 22 | -49.13 | 1.7 | air |  |
| 23 | 86.3436 | 1.2 | 1.834 / 37.17 | element 14 |
| 24 | 9.7 | 3.3 | 1.48749 / 70.24 | element 15 |
| 25 | -31.5477 | d25 | air |  |
| 26 | 22.7664 | 1.6 | 1.48749 / 70.24 | element 16 |
| 27 | 100 | 2.7701 | air |  |
| 28 | infinity | 2.7 | 1.5168 / 64.2 |  |
| 29 | infinity | 1 | air |  |
| 30 | infinity | 0.8 | 1.54437 / 70.51 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 10 | 1.4314E-04 | -2.1112E-07 | -1.6666E-08 | 2.8708E-10 |
| 21 | 1.2791 | -7.607E-05 | -2.6563E-07 | 2.257E-08 | -3.3764E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.82 | mm | 0.0233 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.33 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.34 deg, position 1 | 3.52 | mm | 0.0704 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.33 | mm | 0.008 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.515 deg, position 2 | 3.52 | mm | 0.0704 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.3298 | mm | 0.015 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.725 deg, position 3 | 3.52 | mm | 0.0704 | printed | TABLE-US-00011 or the text next to it |
| f_4 | focal length | position 4 | 44.23 | mm | 0.177 | printed | TABLE-US-00011 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 1.3296 | mm | 0.0221 | printed | TABLE-US-00011 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 4.55 deg, position 4 | 3.52 | mm | 0.0704 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
