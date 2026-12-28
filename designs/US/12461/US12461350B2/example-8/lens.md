# Zoom lens, 16 elements, 18.453 to 102.585 mm, f/3.65 to 5.68

- lens: US12461350B2/example-8
- source: US12461350B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.453 to 102.585
- f_number: 3.65 to 5.68
- half_field_deg: 40.08 to 7.91
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Optical system, optical apparatus and method for
manufacturing the optical system, and zoom optical system, optical apparatus and method for
manufacturing the zoom optical system". It has 16 elements and one aspheric surface. The focal
length is 18.453 to 102.585 mm at f/3.65 to 5.68, with a half field of 40.08 to 7.91 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d24 | d29 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.453 | 3.649 | 40.0795 | 1.925 | 24.941 | 2.033 | 10.413 | 38.265731 |
| 2 | 35.174 | 4.387 | 22.0075 | 16.252 | 13.455 | 4.953 | 7.494 | 48.473858 |
| 3 | 102.585 | 5.676 | 7.912 | 41.483 | 3.243 | 8.771 | 3.675 | 64.108873 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 123.0748 | 1.8 | 1.80518 / 25.43 | element 1 |
| 2 | 58.263 | 6.65 | 1.60311 / 60.68 | element 2 |
| 3 | 1138.2722 | 0.1 | air |  |
| 4 | 59.8952 | 4.4 | 1.66106 / 56.09 | element 3 |
| 5 | 263.2417 | d5 | air |  |
| 6 | 161.2961 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 135.3684 | 1.2 | 1.8061 / 40.94 | element 5 |
| 8 | 14.0958 | 6.05 | air |  |
| 9 | -74.9323 | 1 | 1.8061 / 40.94 | element 6 |
| 10 | 28.3988 | 0.85 | air |  |
| 11 | 23.8014 | 5.5 | 1.84666 / 23.78 | element 7 |
| 12 | -38.653 | 0.2 | air |  |
| 13 | -33.8807 | 1 | 1.8061 / 40.94 | element 8 |
| 14 | 94.5735 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 31.0087 | 1.2 | 1.7552 / 27.51 | element 9 |
| 17 | 15.8999 | 4.4 | 1.49782 / 82.56 | element 10 |
| 18 | -53.0423 | 0.1 | air |  |
| 19 | 28.4992 | 2.5 | 1.618 / 63.38 | element 11 |
| 20 | -146.771 | d20 | air |  |
| 21 | -57.7504 | 0.8 | 1.72916 / 54.66 | element 12 |
| 22 | 13.04 | 2.4 | 1.85026 / 32.35 | element 13 |
| 23 | 35.6734 | 3.4 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | -262.4339 | 3.5 | 1.5168 / 64.12 | element 14 |
| 26 | -22.7054 | 0.4 | air |  |
| 27 | 51.9563 | 6.7 | 1.48749 / 70.45 | element 15 |
| 28 | -16.7199 | 1.2 | 1.85026 / 32.35 | element 16 |
| 29 | -68.5435 | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 81.273 | 4.41E-06 | -3.56E-08 | 1.04E-10 | -2.46E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.453 | mm | 0.0738 | printed | TABLE-US-00008 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.266 | mm | 0.153 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 40.0795 deg, position 1 | 14.75 | mm | 0.295 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 35.174 | mm | 0.141 | printed | TABLE-US-00008 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 48.474 | mm | 0.194 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 22.0075 deg, position 2 | 14.75 | mm | 0.295 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 102.585 | mm | 0.41 | printed | TABLE-US-00008 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 64.107 | mm | 0.256 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.912 deg, position 3 | 14.75 | mm | 0.295 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
