# Zoom lens, 18 elements, 18.4 to 102.5 mm, f/3.7 to 5.9

- lens: US7974012B2/example-7
- source: US7974012B2
- example: Example 7, TABLE-US-00030 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.4 to 102.5
- f_number: 3.7 to 5.9
- half_field_deg: 38.7 to 7.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system, optical device with the zoom
lens system, and method of manufacturing the zoom lens system". It has 18 elements and 3 aspheric
surfaces. The focal length is 18.4 to 102.5 mm at f/3.7 to 5.9, with a half field of 38.7 to 7.6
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

| position | focal length | F-number | half field (deg) | d5 | d14 | d20 | d27 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.4 | 3.7 | 38.7 | 1.805 | 17.359 | 2.4 | 3.997 | 38.850146 |
| 2 | 55 | 5.2 | 13.9 | 23.781 | 4.967 | 4.774 | 1.547 | 61.185194 |
| 3 | 102.5 | 5.9 | 7.6 | 35.291 | 0.2 | 5.3 | 1 | 73.84854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 124.9637 | 1.8 | 1.84666 / 23.78 | element 1 |
| 2 | 56.883 | 7.1441 | 1.612832 / 63.88 | element 2 |
| 3 | -7734.1185 | 0.1 | air |  |
| 4 | 49.2404 | 4.415 | 1.753624 / 49.99 | element 3 |
| 5 | 144.3285 | d5 | air |  |
| 6 | 82.4998 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 67.3309 | 1 | 1.765402 / 50.68 | element 5 |
| 8 | 11.5199 | 6.3636 | air |  |
| 9 | -27.5207 | 1 | 1.832009 / 37.22 | element 6 |
| 10 | 33.8876 | 0.7433 | air |  |
| 11 | 28.4691 | 5.4311 | 1.848138 / 23.01 | element 7 |
| 12 | -26.0659 | 0.8224 | air |  |
| 13 | -22.5881 | 1.0028 | 1.831988 / 37.28 | element 8 |
| 14 | -100.4879 | d14 | air |  |
| 15 | infinity | 1.1 | air | stop |
| 16 | 23.7667 | 1.75 | 1.84666 / 23.78 | element 9 |
| 17 | 14.2775 | 4.0262 | 1.519 / 53.27 | element 10 |
| 18 | -84.0994 | 0.2 | air |  |
| 19 | 25.296 | 2.6614 | 1.507189 / 80.31 | element 11 |
| 20 | -199.9118 | d20 | air |  |
| 21 | -48.1707 | 0.15 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -50.0223 | 1 | 1.834 / 37.16 | element 13 |
| 23 | 19.0552 | 0.72 | air |  |
| 24 | 21.6558 | 2.8272 | 1.805181 / 25.43 | element 14 |
| 25 | -1722.7441 | 4.8673 | air |  |
| 26 | -20.2262 | 1 | 1.729242 / 54.65 | element 15 |
| 27 | -31.0886 | d27 | air |  |
| 28 | 37.4227 | 5.5104 | 1.494951 / 66.05 | element 16 |
| 29 | -21.3225 | 0.2115 | air |  |
| 30 | 32.6832 | 7.1815 | 1.48749 / 70.41 | element 17 |
| 31 | -15.2216 | 1.4 | 1.8061 / 40.78 | element 18 |
| 32 | 429.234 | d32 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 9.4276 | 1.4436E-05 | -8.2156E-08 | 1.8205E-10 | -2.5845E-13 |
| 21 | -3.4536 | 1.6708E-05 | -8.0876E-09 | 0 | 0 |
| 32 | 686.4144 | 1.2806E-05 | -2.808E-08 | 2.4899E-11 | -1.0361E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.4 | mm | 0.0736 | printed | TABLE-US-00030 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 38.85 | mm | 0.155 | printed | TABLE-US-00030 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 38.7 deg, position 1 | 14 | mm | 0.28 | printed | TABLE-US-00030 or the text next to it |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | TABLE-US-00030 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 61.185 | mm | 0.245 | printed | TABLE-US-00030 or the text next to it |
| f_3 | focal length | position 3 | 102.5 | mm | 0.41 | printed | TABLE-US-00030 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.846 | mm | 0.295 | printed | TABLE-US-00030 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: Abbe numbers.
