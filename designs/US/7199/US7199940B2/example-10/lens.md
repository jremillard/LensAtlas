# Zoom lens, 15 elements, 5.82 to 44.23 mm, f/2.78 to 4.1

- lens: US7199940B2/example-10
- source: US7199940B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 5.82 to 44.23
- f_number: 2.78 to 4.1
- half_field_deg: 32.7 to 4.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 15 elements and one
aspheric surface. The focal length is 5.82 to 44.23 mm at f/2.78 to 4.1, with a half field of 32.7
to 4.53 degrees. The table gives 4 positions.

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
| 1 | 5.82 | 2.78 | 32.705 | 1.6 | 21.4272 | 9.5165 | 2.6562 | 1.300102 |
| 2 | 16.27 | 3.17 | 12.205 | 13.1964 | 9.832 | 4.1914 | 10.3094 | 1.30026 |
| 3 | 30 | 3.51 | 6.655 | 18.5357 | 5.8827 | 3.8756 | 14.5025 | 1.300179 |
| 4 | 44.23 | 4.1 | 4.525 | 19.5242 | 2.8026 | 3.6555 | 21.4177 | 1.300243 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.1623 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 35.3843 | 5.3 | 1.6968 / 55.52 | element 2 |
| 3 | -403.4706 | 0.1 | air |  |
| 4 | 23 | 3.65 | 1.49782 / 82.52 | element 3 |
| 5 | 56.7395 | d5 | air |  |
| 6 | 28.9849 | 1.1 | 1.83481 / 42.72 | element 4 |
| 7 | 8.4431 | 2.9 | air |  |
| 8 | -31.5003 | 1.35 | 1.713 / 53.85 | element 5 |
| 9 | 7.7737 | 0.45 | air |  |
| 10 | 8.6356 | 3.1 | 1.84666 / 23.78 | element 6 |
| 11 | 216.9322 | 0.95 | air |  |
| 12 | -12.3144 | 1.2 | 1.713 / 53.85 | element 7 |
| 13 | -69.802 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 17.5716 | 0.9 | 1.8061 / 40.94 | element 8 |
| 16 | 10 | 3.2 | 1.49782 / 82.52 | element 9 |
| 17 | -33.3548 | 0.55 | air |  |
| 18 | 17.5774 | 2 | 1.48749 / 70.24 | element 10 |
| 19 | -52.9813 | 0.9 | 1.56384 / 60.69 | element 11 |
| 20 | 50 | d20 | air |  |
| 21 | 18.7998 | 2.5 | 1.58913 / 61.24 | element 12, asphere |
| 22 | -36.7012 | 1.6 | air |  |
| 23 | 59.301 | 1.2 | 1.834 / 37.17 | element 13 |
| 24 | 9.7 | 2.5 | 1.48749 / 70.24 | element 14 |
| 25 | -70.3391 | d25 | air |  |
| 26 | 32.9284 | 1.45 | 1.48749 / 70.24 | element 15 |
| 27 | 100 | 2.8001 | air |  |
| 28 | infinity | 2.7 | 1.54437 / 70.51 |  |
| 29 | infinity | 1 | air |  |
| 30 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 31 | infinity | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0.0227 | -6.8989E-05 | 1.006E-06 | -6.1528E-08 | 1.1967E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.82 | mm | 0.0233 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.3001 | mm | 0.006 | printed | TABLE-US-00010 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.705 deg, position 1 | 3.52 | mm | 0.0704 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 16.27 | mm | 0.0651 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.3002 | mm | 0.00813 | printed | TABLE-US-00010 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 12.205 deg, position 2 | 3.52 | mm | 0.0704 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 30 | mm | 0.12 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.3003 | mm | 0.015 | printed | TABLE-US-00010 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.655 deg, position 3 | 3.52 | mm | 0.0704 | printed | TABLE-US-00010 or the text next to it |
| f_4 | focal length | position 4 | 44.23 | mm | 0.177 | printed | TABLE-US-00010 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 1.3005 | mm | 0.0221 | printed | TABLE-US-00010 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 4.525 deg, position 4 | 3.52 | mm | 0.0704 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
