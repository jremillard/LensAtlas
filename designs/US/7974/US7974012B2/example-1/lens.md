# Zoom lens, 18 elements, 18.4 to 102.5 mm, f/3.5 to 5.8

- lens: US7974012B2/example-1
- source: US7974012B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 102.5
- f_number: 3.5 to 5.8
- half_field_deg: 38.7 to 7.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with the zoom
lens system, and method of manufacturing the zoom lens system". It has 18 elements and 3 aspheric
surfaces. The focal length is 18.4 to 102.5 mm at f/3.5 to 5.8, with a half field of 38.7 to 7.7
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
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d26 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.4 | 3.5 | 38.7 | 1.814 | 18.119 | 2.471 | 3.892 | 40.001196 |
| 2 | 55 | 4.7 | 14 | 23.307 | 5.749 | 4.753 | 1.611 | 60.991169 |
| 3 | 102.5 | 5.8 | 7.7 | 31.451 | 0.289 | 5.363 | 1 | 82.307064 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 148.6804 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 53.5195 | 6.9847 | 1.672275 / 56.45 | element 2 |
| 3 | 1203.8588 | 0.1 | air |  |
| 4 | 45.7199 | 4.415 | 1.770984 / 48.95 | element 3 |
| 5 | 136.8162 | d5 | air |  |
| 6 | 87.1098 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 65 | 1 | 1.764943 / 50.73 | element 5 |
| 8 | 12.2656 | 6.3636 | air |  |
| 9 | -29.343 | 1 | 1.833873 / 42.62 | element 6 |
| 10 | 36.0783 | 0.6211 | air |  |
| 11 | 29.3049 | 5.2003 | 1.847995 / 23.07 | element 7 |
| 12 | -27.323 | 1.0791 | air |  |
| 13 | -19.6728 | 1.0028 | 1.833079 / 39.93 | element 8 |
| 14 | -72.9545 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | 31.0569 | 1.75 | 1.84666 / 23.78 | element 9 |
| 17 | 18.916 | 4.1954 | 1.519 / 69.2 | element 10 |
| 18 | -28.5216 | 0.2 | air |  |
| 19 | 22.7713 | 2.4518 | 1.498 / 82.49 | element 11 |
| 20 | 172.4901 | d20 | air |  |
| 21 | -47.0722 | 0.15 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -44.0722 | 1 | 1.834 / 37.16 | element 13 |
| 23 | 14.9882 | 3.0239 | 1.805181 / 25.43 | element 14 |
| 24 | 182.1551 | 4.8081 | air |  |
| 25 | -16.4968 | 1 | 1.818577 / 43.03 | element 15 |
| 26 | -34.2785 | d26 | air |  |
| 27 | 61.8619 | 5.5935 | 1.538373 / 65.57 | element 16 |
| 28 | -19.6512 | 0.7 | air |  |
| 29 | 50.3975 | 7.5 | 1.48749 / 70.41 | element 17 |
| 30 | -15.1843 | 1.4 | 1.8061 / 40.78 | element 18 |
| 31 | -55.8591 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | -47.1784 | 2.7511E-05 | -7.34E-08 | 1.3187E-10 | 5.4429E-14 |
| 21 | 9.3116 | 2.4342E-05 | 2.4824E-08 | 0 | 0 |
| 31 | 3.0858 | 1.211E-05 | -3.6707E-09 | -4.2756E-11 | -2.4115E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 40 | mm | 0.16 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.7 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.991 | mm | 0.244 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 82.306 | mm | 0.329 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers, conic
  constants.
