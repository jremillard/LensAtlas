# Zoom lens, 10 elements, 29 to 91.7 mm, f/4.1 to 5.8

- lens: US8908283B2/example-3
- source: US8908283B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29 to 91.7
- f_number: 4.1 to 5.8
- half_field_deg: 38.3 to 13.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, imaging apparatus, and method for
forming image by the optical system". It has 10 elements and one aspheric surface. The focal length
is 29 to 91.7 mm at f/4.1 to 5.8, with a half field of 38.3 to 13.15 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d16 | d18 |
|---|---|---|---|---|---|---|
| 1 | 29 | 4.1 | 38.3 | 42.02 | 2.37 | 38.912561 |
| 2 | 50 | 4.5 | 23.4 | 18.05 | 6.72 | 51.279766 |
| 3 | 91.7 | 5.8 | 13.15 | 2.89 | 15.04 | 75.043758 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.7484 | 1.8 | 1.883 / 40.8 | element 1 |
| 2 | 19.007 | 8.5 | air |  |
| 3 | 81.861 | 1.6 | 1.7725 / 49.6 | element 2 |
| 4 | 52.8 | 0.2 | 1.55389 / 38.1 | element 3 |
| 5 | 43.1816 | 2.75 | air | asphere |
| 6 | 29.7977 | 3.5 | 1.94595 / 18 | element 4 |
| 7 | 41.6291 | d7 | air |  |
| 8 | 27.9527 | 5.7 | 1.62041 / 60.3 | element 5 |
| 9 | -57.7149 | 1 | 1.801 / 35 | element 6 |
| 10 | -526.6817 | 1.5 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 20.937 | 6.75 | 1.6516 / 58.5 | element 7 |
| 13 | -36.7727 | 5 | 1.834 / 37.2 | element 8 |
| 14 | 14.8195 | 1.5 | air |  |
| 15 | 27.457 | 4 | 1.58144 / 40.8 | element 9 |
| 16 | -68.0982 | d16 | air |  |
| 17 | -83.5171 | 1 | 1.5168 / 64.1 | element 10 |
| 18 | -237.5589 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | -3.442 | -4.018E-07 | 7.7512E-09 | -2.3967E-10 | 1.025E-12 | -1.955E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29 | mm | 0.116 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.91 | mm | 0.156 | printed | TABLE-US-00003 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.3 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 51.29 | mm | 0.205 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 91.7 | mm | 0.367 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.04 | mm | 0.3 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
