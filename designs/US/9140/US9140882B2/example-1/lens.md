# Zoom lens, 15 elements, 4.05 to 176.3 mm, f/2.92 to 6.13

- lens: US9140882B2/example-1
- source: US9140882B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.05 to 176.3
- f_number: 2.92 to 6.13
- half_field_deg: 44.95 to 1.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
manufacturing the zoom lens". It has 15 elements and 4 aspheric surfaces. The focal length is 4.05
to 176.3 mm at f/2.92 to 6.13, with a half field of 44.95 to 1.29 degrees. The table gives 5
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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d24 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 4.05 | 2.92177 | 44.95413 | 0.89999 | 35.8552 | 5.90788 | 3.85699 |
| 2 | 10.8 | 3.69237 | 20.71051 | 15.66279 | 15.78868 | 6.09366 | 10.8457 |
| 3 | 27.0015 | 4.52356 | 8.51524 | 33.38828 | 7.97902 | 5.49573 | 18.96913 |
| 4 | 68.8 | 5.02635 | 3.37359 | 48.83598 | 3.51541 | 5.49573 | 23.46913 |
| 5 | 176.29999 | 6.13185 | 1.29406 | 57.34782 | 1.85 | 30.46324 | 3.00164 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 203.3006 | 1.8 | 1.910822 / 35.25 | element 1 |
| 2 | 65.1862 | 4.8 | 1.49782 / 82.57 | element 2 |
| 3 | -820.7729 | 0.2 | air |  |
| 4 | 78.2775 | 3.1 | 1.59319 / 67.9 | element 3 |
| 5 | 542.4719 | 0.1 | air |  |
| 6 | 46.5099 | 3.4 | 1.49782 / 82.57 | element 4 |
| 7 | 181.9339 | d7 | air |  |
| 8 | 133.0132 | 1.1 | 1.883 / 40.66 | element 5 |
| 9 | 7.6782 | 4.55 | air |  |
| 10 | -29.9377 | 0.9 | 1.7725 / 49.62 | element 6 |
| 11 | 29.2422 | 0.2 | air |  |
| 12 | 15.4896 | 4.4 | 1.80518 / 25.45 | element 7 |
| 13 | -14.1793 | 1 | 1.883 / 40.66 | element 8 |
| 14 | 142.5969 | d14 | air |  |
| 15 | infinity | 0.75 | air | stop |
| 16 | 9.8656 | 2.4 | 1.592014 / 67.02 | element 9, asphere |
| 17 | -99.2236 | 0.2 | air | asphere |
| 18 | 8.1763 | 2.4 | 1.49782 / 82.57 | element 10 |
| 19 | -338.7212 | 0.9 | 1.834 / 37.18 | element 11 |
| 20 | 6.5839 | 1.76 | air |  |
| 21 | 14.4704 | 1.7 | 1.6935 / 53.2 | element 12, asphere |
| 22 | -101.46 | 1.7137 | air | asphere |
| 23 | 58.9827 | 0.8 | 1.83481 / 42.73 | element 13 |
| 24 | 21.3624 | d24 | air |  |
| 25 | 15.2939 | 2 | 1.48749 / 70.32 | element 14 |
| 26 | -41.9992 | 0.8 | 1.801 / 34.92 | element 15 |
| 27 | -1222.1037 | d27 | air |  |
| 28 | infinity | 0.21 | 1.5168 / 63.88 |  |
| 29 | infinity | 0.39 | air |  |
| 30 | infinity | 0.5 | 1.5168 / 63.88 |  |
| 31 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 16 | 0.3074 | -1.17642E-04 | -1.10244E-06 |
| 17 | 0 | -2.52399E-05 | 8.16603E-07 |
| 21 | -3.703 | 8.76599E-05 | 1.38455E-05 |
| 22 | 9 | 3.16349E-05 | 1.36321E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.05 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.95413 deg, position 1 | 3.5 | mm | 0.07 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 20.71051 deg, position 2 | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 27.0015 | mm | 0.108 | printed | TABLE-US-00001 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 8.51524 deg, position 3 | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.0135 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 68.8 | mm | 0.275 | printed | TABLE-US-00001 or the text next to it |
| ih_4 | image height of the chief ray, magnitude | 3.37359 deg, position 4 | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.53 | mm | 0.0344 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 176.29999 | mm | 0.705 | printed | TABLE-US-00001 or the text next to it |
| ih_5 | image height of the chief ray, magnitude | 1.29406 deg, position 5 | 3.9 | mm | 0.078 | printed | TABLE-US-00001 or the text next to it |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 0.53 | mm | 0.0881 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: positions,
  thicknesses, distance to the image.
- Printed Y (7.0 at wide angle, 7.8 otherwise) is taken as the image diameter; half of it is the
  image height. D7 of the fifth position is printed as 'V57.34782' and read as 57.34782.
- **Doubtful value** `ih_1` (calculated 3.29994): half of the printed Y=7.00 is 3.5; the
  prescription gives 3.3 at the printed half field.
- **Doubtful values** `ih_2` (calculated 4.04997), `ih_3` (calculated 4.05), `ih_4` (calculated
  4.05001), `ih_5` (calculated 4.04998): half of the printed Y=7.80 is 3.9; the prescription gives
  4.05 at the printed half field.
