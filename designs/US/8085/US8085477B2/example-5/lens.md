# Zoom lens, 7 elements, 5.016 to 14.094 mm, f/2.84 to 5.17

- lens: US8085477B2/example-5
- source: US8085477B2
- example: Numerical Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.016 to 14.094
- f_number: 2.84 to 5.17
- half_field_deg: 32.5 to 10.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Image forming optical system and electronic
image pickup apparatus using the same". It has 7 elements and 6 aspheric surfaces. The focal length
is 5.016 to 14.094 mm at f/2.84 to 5.17, with a half field of 32.5 to 10.9 degrees. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 5.01624 | 2.8438 | 32.5 | 8.22258 | 2.60434 | 2.17407 | 0.38444 |
| 2 | 8.40472 | 3.7587 | 18.2 | 3.78587 | 5.76071 | 1.81161 | 0.38807 |
| 3 | 14.0942 | 5.1698 | 10.9 | 0.8 | 10.16598 | 1.689 | 0.39522 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -8.7248 | 0.51 | 1.58313 / 59.38 | element 1, asphere |
| 2 | 11.5405 | 0.7 | 2.10223 / 16.77 | element 2 |
| 3 | 19 | d3 | air | asphere |
| 4 | infinity | -0.2 | air | stop |
| 5 | 5.5575 | 1.25 | 1.76802 / 49.24 | element 3, asphere |
| 6 | -8.8354 | 0.2 | air | asphere |
| 7 | 6.833 | 0.9 | 1.883 / 40.76 | element 4 |
| 8 | 100 | 0.4 | 1.84666 / 23.78 | element 5 |
| 9 | 2.8989 | d9 | air |  |
| 10 | -116.1817 | 1.7 | 1.81474 / 37.03 | element 6 |
| 11 | -7.2698 | d11 | air | asphere |
| 12 | -8.5 | 0.5 | 1.52542 / 55.78 | element 7, asphere |
| 13 | -25 | 0.2 | air |  |
| 14 | infinity | 0.4 | 1.51633 / 64.14 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | -2.7964 | 4.9527E-04 | -1.2914E-05 | 2.0317E-07 |
| 3 | -2.1642 | 3.5782E-04 | 3.4794E-06 | -3.6399E-08 |
| 5 | -0.1501 | -5.4199E-03 | -1.9877E-04 | -2.6909E-04 |
| 6 | 0.3537 | -3.7764E-03 | -3.1581E-04 | -1.7462E-04 |
| 11 | 3.0398 | 2.8242E-03 | -2.6491E-04 | 2.1346E-05 |
| 12 | 0 | 7.5456E-03 | -1.7255E-03 | 8.6189E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.01624 | mm | 0.0201 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.38444 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 32.5 deg, position 1 | 2.8 | mm | 0.056 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 8.40472 | mm | 0.0336 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.38807 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 14.0942 | mm | 0.0564 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.39522 | mm | 0.00705 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
