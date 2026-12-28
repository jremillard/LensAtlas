# Zoom lens, 19 elements, 28.8 to 291.9 mm, f/3.6 to 5.9

- lens: US8736968B2/example-5
- source: US8736968B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.8 to 291.9
- f_number: 3.6 to 5.9
- half_field_deg: 38.15 to 4.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus having same, and
method of manufacturing zoom lens". It has 19 elements and 3 aspheric surfaces. The focal length is
28.8 to 291.9 mm at f/3.6 to 5.9, with a half field of 38.15 to 4.1 degrees. The table gives 3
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
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d22 | d27 | d34 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 3.6 | 38.15 | 2.226 | 31 | 1.523 | 6.332 | 38.666384 |
| 2 | 100 | 5.4 | 11.7 | 38.148 | 14.096 | 5.269 | 2.586 | 65.895809 |
| 3 | 291.9 | 5.9 | 4.1 | 64.584 | 1.917 | 6.049 | 1.806 | 78.368923 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.2669 | 1 | 1.85026 / 32.35 | element 1 |
| 2 | 65.63 | 10.06 | 1.49782 / 82.56 | element 2 |
| 3 | -11797.766 | 0.1 | air |  |
| 4 | 69.1189 | 6.568 | 1.59319 / 67.87 | element 3 |
| 5 | 585.6642 | d5 | air |  |
| 6 | 112.841 | 1 | 1.76684 / 46.82 | element 4, asphere |
| 7 | 17.9479 | 7.242 | air |  |
| 8 | -46.5542 | 1 | 1.816 / 46.63 | element 5 |
| 9 | 66.1042 | 0.1 | air |  |
| 10 | 34.803 | 4.801 | 1.84666 / 23.77 | element 6 |
| 11 | -39.9905 | 1.014 | air |  |
| 12 | -27.6099 | 1 | 1.83481 / 42.72 | element 7 |
| 13 | 1177.0768 | d13 | air |  |
| 14 | infinity | 0.5 | air | stop |
| 15 | 45.909 | 3.5 | 1.755 / 52.29 | element 8 |
| 16 | -58.7912 | 0.1 | air |  |
| 17 | 35.0034 | 4.5 | 1.49782 / 82.56 | element 9 |
| 18 | -35.3849 | 1 | 1.79504 / 28.69 | element 10 |
| 19 | 65.258 | 0.1 | air |  |
| 20 | 28.8329 | 1.871 | 1.816 / 46.63 | element 11 |
| 21 | 15.4357 | 6.462 | 1.51742 / 52.32 | element 12 |
| 22 | -87.3182 | d22 | air |  |
| 23 | -117.6399 | 1 | 1.7725 / 49.61 | element 13 |
| 24 | 16.7518 | 3 | 1.85026 / 32.35 | element 14 |
| 25 | 51.4655 | 4.628 | air |  |
| 26 | -24.4461 | 1.2 | 1.713 / 53.89 | element 15, asphere |
| 27 | -58.2076 | d27 | air |  |
| 28 | 73.177 | 5.5 | 1.60311 / 60.68 | element 16 |
| 29 | -24.7896 | 0.166 | air |  |
| 30 | 91.8843 | 6.791 | 1.51823 / 58.89 | element 17 |
| 31 | -18.6935 | 1 | 1.816 / 46.63 | element 18 |
| 32 | -48.9134 | 1.917 | air |  |
| 33 | -24.2966 | 1 | 1.8208 / 42.71 | element 19, asphere |
| 34 | -56.378 | d34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -2 | 1.2946E-06 | 6.9345E-09 | -7.3236E-11 | 2.8299E-13 | -2.9971E-16 |
| 26 | -0.8237 | -1.5504E-06 | 1.8584E-08 | 0 | 0 | 0 |
| 33 | 0 | -4.8013E-06 | -2.8757E-09 | 8.0066E-11 | -2.4817E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.668 | mm | 0.155 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.15 deg, position 1 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 100 | mm | 0.4 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 65.898 | mm | 0.264 | printed | TABLE-US-00005 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 11.7 deg, position 2 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 291.9 | mm | 1.17 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.377 | mm | 0.314 | printed | TABLE-US-00005 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 4.1 deg, position 3 | 21.6 | mm | 0.432 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
