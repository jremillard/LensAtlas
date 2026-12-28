# Zoom lens, 22 elements, 206 to 484.999 mm, f/5.15 to 6.48

- lens: US12591121B2/example-5
- source: US12591121B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 206 to 484.999
- f_number: 5.15 to 6.48
- half_field_deg: 5.84 to 2.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus, and method
for manufacturing zoom optical system". It has 22 elements and one aspheric surface. The focal
length is 206 to 484.999 mm at f/5.15 to 6.48, with a half field of 5.84 to 2.5 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 21.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d24 | d29 | d32 | d36 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 206 | 5.15 | 5.84 | 17.823 | 50.844 | 4.209 | 2.5 | 17.952 | 60.539 |
| 2 | 295.398 | 5.364 | 4.06 | 33.918 | 30.221 | 7.333 | 5.537 | 20.626 | 56.231 |
| 3 | 484.999 | 6.482 | 2.5 | 39.217 | 1 | 4.2 | 16.148 | 41.209 | 52.093 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.63116 | 11.5 | 1.5186 / 69.89 | element 1 |
| 2 | -6427.3971 | 25 | air |  |
| 3 | 94.39021 | 9.5 | 1.496997 / 81.61 | element 2 |
| 4 | -2714.4275 | 2 | 1.79504 / 28.69 | element 3 |
| 5 | 157.60583 | d5 | air |  |
| 6 | 245.33581 | 5.1 | 1.89286 / 20.36 | element 4 |
| 7 | -133.77042 | 1.2 | 1.603 / 65.44 | element 5 |
| 8 | 59.0733 | 4 | air |  |
| 9 | 68.83954 | 5.2 | 1.80809 / 22.74 | element 6 |
| 10 | 656.79367 | 1.2 | 1.903658 / 31.32 | element 7 |
| 11 | 81.34842 | 6.418 | air |  |
| 12 | -78.39816 | 1.2 | 1.902 / 25.26 | element 8 |
| 13 | 196.81417 | d13 | air |  |
| 14 | 159.87776 | 5.6 | 1.437001 / 95.1 | element 9 |
| 15 | -83.33381 | 0.2 | air |  |
| 16 | 84.94804 | 4.7 | 1.496997 / 81.61 | element 10 |
| 17 | -137.07495 | 0.2 | air |  |
| 18 | 75.59916 | 6 | 1.487489 / 70.44 | element 11 |
| 19 | -84.50304 | 1.2 | 1.903658 / 31.32 | element 12 |
| 20 | 250.83493 | 23.715 | air |  |
| 21 | infinity | 10 | air | stop |
| 22 | -166.06414 | 4.4 | 1.854779 / 24.8 | element 13 |
| 23 | -45.80045 | 1 | 1.618 / 63.34 | element 14 |
| 24 | 55.58065 | d24 | air |  |
| 25 | 54.57757 | 4 | 1.720467 / 34.71 | element 15 |
| 26 | -130.35013 | 0.2 | air |  |
| 27 | 37.07653 | 4.4 | 1.6727 / 32.19 | element 16 |
| 28 | -68.45113 | 1 | 1.86074 / 23.08 | element 17 |
| 29 | 39.45171 | d29 | air |  |
| 30 | 100.87591 | 2 | 1.68893 / 31.16 | element 18 |
| 31 | -136.99706 | 1 | 1.83481 / 42.73 | element 19 |
| 32 | 35.15552 | d32 | air |  |
| 33 | 602.8964 | 0.1 | 1.56093 / 36.64 | element 20, asphere |
| 34 | 291.73653 | 1 | 1.816 / 46.59 | element 21 |
| 35 | 37.17378 | 7 | 1.64769 / 33.72 | element 22 |
| 36 | -105.27614 | d36 | air |  |
| 37 | infinity | 1.6 | 1.5168 / 63.88 |  |
| 38 | infinity | 0.5 | air | added in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 33 | 0 | 1.59106E-06 | 3.27161E-09 | -1.06659E-11 | 1.58785E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 206 | mm | 0.824 | printed | TABLE-US-00013 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 62.638 | mm | 0.251 | printed | TABLE-US-00013 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 5.84 deg, position 1 | 21.63 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 295.398 | mm | 1.18 | printed | TABLE-US-00013 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 58.331 | mm | 0.233 | printed | TABLE-US-00013 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 4.06 deg, position 2 | 21.63 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 484.999 | mm | 1.94 | printed | TABLE-US-00013 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 54.193 | mm | 0.242 | printed | TABLE-US-00013 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 2.5 deg, position 3 | 21.63 | mm | 0.433 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, number
  of surfaces.
- A 0.5 mm air gap behind the last filter, not listed in the lens table, is taken from the printed
  back focus.
