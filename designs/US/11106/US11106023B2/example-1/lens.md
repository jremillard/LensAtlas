# Zoom lens, 14 elements, 24.72 to 67.91 mm, f/4

- lens: US11106023B2/example-1
- source: US11106023B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.72 to 67.91
- f_number: 4
- half_field_deg: 43.3 to 16.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements and 4
aspheric surfaces. The focal length is 24.72 to 67.91 mm at f/4, with a half field of 43.3 to 16.7
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d18 | d22 | d26 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 24.72 | 4 | 43.3 | 1.6 | 23.69 | 4.579 | 8.245 | 13.858 | 0.1 |
| 2 | 46.31 | 4 | 24 | 17.195 | 8.562 | 8.446 | 4.378 | 26.785 | 0.101 |
| 3 | 67.91 | 4 | 16.7 | 31.254 | 2.895 | 10.823 | 2 | 34.444 | 0.101 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73 | 2.15 | 1.84666 / 23.8 | element 1 |
| 2 | 47.49515 | 8.6 | 1.755 / 52.3 | element 2 |
| 3 | 417.0433 | d3 | air |  |
| 4 | 400 | 1.8 | 1.74353 / 49.5 | element 3 |
| 5 | 17.04241 | 8.087 | air | asphere |
| 6 | -181.13172 | 1.35 | 1.755 / 52.3 | element 4 |
| 7 | 49.98466 | 2.108 | air |  |
| 8 | 37.80684 | 3.693 | 2.00069 / 25.5 | element 5 |
| 9 | 235.22758 | d9 | air |  |
| 10 | infinity | 1.5 | air | stop |
| 11 | 25.88353 | 4.048 | 1.55332 / 71.7 | element 6, asphere |
| 12 | -254.63176 | 0.8 | air |  |
| 13 | 52.19394 | 1 | 1.83481 / 42.7 | element 7 |
| 14 | 26.38369 | 3.546 | 1.618 / 63.3 | element 8 |
| 15 | -150 | 3.743 | air |  |
| 16 | -33.68615 | 1 | 1.816 / 46.6 | element 9 |
| 17 | 17.28639 | 6.494 | 1.59319 / 67.9 | element 10 |
| 18 | -23.04098 | d18 | air |  |
| 19 | -22.45485 | 1 | 1.801 / 34.9 | element 11 |
| 20 | -41.05177 | 0.103 | air |  |
| 21 | 59.92172 | 6.115 | 1.59201 / 67 | element 12 |
| 22 | -26.25646 | d22 | air | asphere |
| 23 | -40.60645 | 3.489 | 1.58913 / 61.2 | element 13 |
| 24 | -24 | 5.786 | air | asphere |
| 25 | -24.36536 | 1.5 | 1.618 / 63.3 | element 14 |
| 26 | 107.45414 | d26 | air |  |
| 27 | infinity | 1.6 | 1.5168 / 64.1 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 2.11342E-05 | 4.21453E-08 | -3.77216E-11 | 4.44697E-13 |
| 11 | 0 | -5.01541E-06 | 1.10914E-09 | 4.72876E-11 | -3.5528E-13 |
| 22 | 0 | 1.52181E-05 | -2.0973E-08 | -1.77284E-11 | -1.36838E-13 |
| 24 | 0 | 0 | 3.56902E-08 | -3.36788E-11 | 3.80333E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.72 | mm | 0.0989 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface with power | position 1 | 15.558 | mm | 0.0622 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.3 deg, position 1 | 21.7 | mm | 0.434 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 46.31 | mm | 0.185 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface with power | position 2 | 28.486 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 67.91 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface with power | position 3 | 36.144 | mm | 0.145 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `ih_1`
  (calculated 21.2265). The patent means something else, or the number was misread.
