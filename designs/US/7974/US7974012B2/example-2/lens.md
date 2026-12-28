# Zoom lens, 18 elements, 18.4 to 102.5 mm, f/3.6 to 5.8

- lens: US7974012B2/example-2
- source: US7974012B2
- example: Example 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 102.5
- f_number: 3.6 to 5.8
- half_field_deg: 38.7 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with the zoom
lens system, and method of manufacturing the zoom lens system". It has 18 elements and 3 aspheric
surfaces. The focal length is 18.4 to 102.5 mm at f/3.6 to 5.8, with a half field of 38.7 to 7.6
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
| 1 | 18.4 | 3.6 | 38.7 | 1.805 | 17.359 | 2.4 | 3.9 | 39.590247 |
| 2 | 55 | 5.1 | 13.9 | 23.781 | 4.967 | 4.774 | 1.526 | 61.926028 |
| 3 | 102.5 | 5.8 | 7.6 | 35.292 | 0.2 | 5.3 | 1 | 74.547639 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 141.9672 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 59.7282 | 7.1441 | 1.612832 / 63.88 | element 2 |
| 3 | -804.2555 | 0.1 | air |  |
| 4 | 48.3636 | 4.415 | 1.753624 / 49.99 | element 3 |
| 5 | 134.2879 | d5 | air |  |
| 6 | 82.4998 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 67.3309 | 1 | 1.765402 / 50.68 | element 5 |
| 8 | 12.0115 | 6.3636 | air |  |
| 9 | -27.7455 | 1 | 1.832009 / 37.22 | element 6 |
| 10 | 30.1271 | 0.7433 | air |  |
| 11 | 27.3964 | 5.4311 | 1.848138 / 23.01 | element 7 |
| 12 | -24.9508 | 0.8224 | air |  |
| 13 | -20.1588 | 1.0028 | 1.831988 / 37.28 | element 8 |
| 14 | -77.9331 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | 25.6704 | 1.75 | 1.84666 / 23.78 | element 9 |
| 17 | 14.9708 | 4.0262 | 1.519 / 53.27 | element 10 |
| 18 | -77.373 | 0.2 | air |  |
| 19 | 26.5715 | 2.6614 | 1.507189 / 80.31 | element 11 |
| 20 | -108.7086 | d20 | air |  |
| 21 | -48.1707 | 0.15 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -50.0223 | 1 | 1.834 / 37.16 | element 13 |
| 23 | 16.6138 | 2.8272 | 1.805181 / 25.43 | element 14 |
| 24 | 142.9395 | 4.6 | air |  |
| 25 | -17.7429 | 1 | 1.729242 / 54.65 | element 15 |
| 26 | -23.979 | d26 | air |  |
| 27 | 49.0756 | 5.5104 | 1.494951 / 66.05 | element 16 |
| 28 | -20.6592 | 0.2115 | air |  |
| 29 | 32.8049 | 7.1815 | 1.48749 / 70.41 | element 17 |
| 30 | -15.5785 | 1.4 | 1.8061 / 40.78 | element 18 |
| 31 | -656.8808 | d31 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 13.0947 | 1.4696E-05 | -6.4804E-08 | 1.0171E-10 | -3.1116E-14 |
| 21 | -0.0124 | 1.3777E-05 | -2.4322E-08 | 0 | 0 |
| 31 | 673.6493 | 1.0175E-05 | -3.1794E-08 | 4.9092E-11 | -9.156E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | TABLE-US-00006 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 39.591 | mm | 0.158 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.7 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | TABLE-US-00006 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.928 | mm | 0.248 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | TABLE-US-00006 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.55 | mm | 0.298 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
