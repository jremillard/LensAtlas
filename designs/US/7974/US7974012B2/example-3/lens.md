# Zoom lens, 17 elements, 18.4 to 102.5 mm, f/3.7 to 5.9

- lens: US7974012B2/example-3
- source: US7974012B2
- example: Example 3, TABLE-US-00011 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 102.5
- f_number: 3.7 to 5.9
- half_field_deg: 38.6 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with the zoom
lens system, and method of manufacturing the zoom lens system". It has 17 elements and 3 aspheric
surfaces. The focal length is 18.4 to 102.5 mm at f/3.7 to 5.9, with a half field of 38.6 to 7.6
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
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d24 | d31 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.4 | 3.7 | 38.6 | 1.79 | 20.718 | 2.032 | 9.402 | 38.399728 |
| 2 | 54 | 5.1 | 14 | 23.037 | 7.77 | 6.185 | 5.249 | 56.889225 |
| 3 | 102.5 | 5.9 | 7.6 | 34.787 | 3 | 7.782 | 3.652 | 67.198089 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 168.5241 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 63.9191 | 7.2344 | 1.60311 / 60.67 | element 2 |
| 3 | -300.0632 | 0.1 | air |  |
| 4 | 46.7411 | 4.4 | 1.6968 / 55.52 | element 3 |
| 5 | 136.3067 | d5 | air |  |
| 6 | 103.2719 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 90 | 1.25 | 1.83481 / 42.72 | element 5 |
| 8 | 11.9191 | 5.6078 | air |  |
| 9 | -56.6965 | 1 | 1.83481 / 42.72 | element 6 |
| 10 | 30.5436 | 0.3053 | air |  |
| 11 | 21.3769 | 5.4731 | 1.84666 / 23.78 | element 7 |
| 12 | -30.9544 | 0.3 | air |  |
| 13 | -25.6945 | 1 | 1.83481 / 42.72 | element 8 |
| 14 | 127.3435 | d14 | air |  |
| 15 | infinity | 0.4 | air | stop |
| 16 | 26.9094 | 1 | 1.80518 / 25.43 | element 9 |
| 17 | 14.3402 | 4.1 | 1.5168 / 64.11 | element 10 |
| 18 | -54.4001 | 0.2 | air |  |
| 19 | 28.1865 | 2.777 | 1.49782 / 82.56 | element 11 |
| 20 | -48.6011 | d20 | air |  |
| 21 | -42.8743 | 1 | 1.8061 / 40.94 | element 12, asphere |
| 22 | 15.6173 | 2.4 | 1.84666 / 23.78 | element 13 |
| 23 | 61.0904 | 3 | air |  |
| 24 | infinity | d24 | air |  |
| 25 | -18.2298 | 1 | 1.48749 / 70.4 | element 14 |
| 26 | -33.1351 | 0.1 | air |  |
| 27 | 53.1321 | 5.8599 | 1.58913 / 61.18 | element 15 |
| 28 | -19.876 | 0.5 | air | asphere |
| 29 | 49.8623 | 7.25 | 1.48749 / 70.44 | element 16 |
| 30 | -15.8905 | 1.4 | 1.801 / 34.96 | element 17 |
| 31 | -831.522 | d31 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 23.2949 | 2.55426E-06 | -2.76351E-08 | 2.3773E-11 | -3.74852E-14 |
| 21 | -5.6845 | -3.66407E-06 | 2.99667E-08 | 0 | 0 |
| 28 | -0.0801 | 1.1882E-05 | 1.03377E-08 | 1.69107E-11 | -4.18115E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.4 | mm | 0.154 | printed | TABLE-US-00011 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.6 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 54 | mm | 0.216 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 56.889 | mm | 0.228 | printed | TABLE-US-00011 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 14 deg, position 2 | 14 | mm | 0.28 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 67.2 | mm | 0.269 | printed | TABLE-US-00011 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.6 deg, position 3 | 14 | mm | 0.28 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, Abbe numbers, stop.
