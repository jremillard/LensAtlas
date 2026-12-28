# Zoom lens, 14 elements, 10.298 to 48.5 mm, f/3.6 to 5.79

- lens: US10451858B2/table-1
- source: US10451858B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 10.298 to 48.5
- f_number: 3.6 to 5.79
- half_field_deg: 39.76 to 9.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical device and method for
manufacturing the zoom optical system". It has 14 elements and 4 aspheric surfaces. The focal length
is 10.298 to 48.5 mm at f/3.6 to 5.79, with a half field of 39.76 to 9.17 degrees. The table gives 3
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
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d12 | d14 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 10.29845 | 3.6 | 39.76047 | 1.8 | 18.49692 | 3.61695 | 5.42688 | 13.256088 |
| 2 | 32.00216 | 5.06 | 13.63173 | 16.93666 | 5.54052 | 3.90524 | 19.42534 | 13.256167 |
| 3 | 48.49978 | 5.79 | 9.16599 | 22.35926 | 1.80069 | 5.82908 | 25.58847 | 13.25626 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 132.7211 | 1.6 | 1.84666 / 23.8 | element 1 |
| 2 | 54.2419 | 4.5271 | 1.58913 / 61.22 | element 2 |
| 3 | -1401.4921 | 0.1 | air |  |
| 4 | 36.9475 | 4.0173 | 1.6968 / 55.52 | element 3 |
| 5 | 200.3945 | d5 | air |  |
| 6 | 510 | 0.08 | 1.56093 / 36.64 | element 4, asphere |
| 7 | 288.8364 | 1 | 1.816 / 46.59 | element 5 |
| 8 | 8.8676 | 4.8531 | air |  |
| 9 | -23.6529 | 0.9 | 1.6968 / 55.52 | element 6 |
| 10 | 37.1909 | 0.7644 | air |  |
| 11 | 21.6553 | 2.6218 | 1.80809 / 22.74 | element 7 |
| 12 | -149.6082 | d12 | air |  |
| 13 | 31.4469 | 1.4931 | 1.58913 / 61.15 | element 8, asphere |
| 14 | -454.8143 | d14 | air | asphere |
| 15 | infinity | 1.7118 | air | stop |
| 16 | 17.8093 | 0.9 | 1.834 / 37.18 | element 9 |
| 17 | 10.8731 | 2.4554 | 1.49782 / 82.57 | element 10 |
| 18 | -36.974 | 1.5005 | air |  |
| 19 | 14.0517 | 2.3992 | 1.51823 / 58.82 | element 11 |
| 20 | -15.0205 | 1.0034 | 1.85135 / 40.13 | element 12 |
| 21 | -25.0875 | 0.2985 | air | asphere |
| 22 | 23.6629 | 2.4328 | 1.90265 / 35.73 | element 13 |
| 23 | 8.652 | d23 | air |  |
| 24 | -29.8985 | 2.0872 | 1.61772 / 49.81 | element 14 |
| 25 | -17.6129 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.30134E-05 | 5.20059E-08 | -1.38176E-09 | 6.06866E-12 |
| 13 | -0.6678 | 5.5597E-05 | 3.96498E-07 | 3.97804E-09 | 0 |
| 14 | 3 | 9.44678E-05 | 5.47705E-07 | 1.37698E-23 | 0 |
| 21 | -2.0412 | 8.0784E-06 | -1.60525E-07 | -3.84486E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 10.29845 | mm | 0.0412 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.25602 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 39.76047 deg, position 1 | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 32.00216 | mm | 0.128 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 13.25602 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 13.63173 deg, position 2 | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 48.49978 | mm | 0.194 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 13.25602 | mm | 0.053 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 9.16599 deg, position 3 | 8 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
