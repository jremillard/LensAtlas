# Zoom lens, 12 elements, 12.26 to 25.74 mm, f/5.15 to 7.06

- lens: US12809137B2/example-18
- source: US12809137B2
- example: Example 18, TABLE-US-00052 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.26 to 25.74
- f_number: 5.15 to 7.06
- half_field_deg: 54.2 to 29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 12 elements and 7 aspheric surfaces. The focal length is 12.26 to 25.74
mm at f/5.15 to 7.06, with a half field of 54.2 to 29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d10 | d19 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 12.26 | 5.15 | 54.2 | 17.55 | 4.17 | 0.08 | 11.54 | 12.91 |
| 2 | 17.34 | 5.84 | 40.6 | 8.11 | 2.95 | 1.04 | 7.45 | 20.92 |
| 3 | 25.74 | 7.06 | 29 | 1.78 | 0.01 | 1.76 | 5.84 | 30.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 77.0925 | 3 | 1.755 / 52.32 | element 1 |
| 2 | 354.1374 | 0.05 | air |  |
| 3 | 152.7158 | 0.9998 | 1.5168 / 64.2 | element 2 |
| 4 | 12.4999 | 5.8467 | air |  |
| 5 | 187.576 | 1.5963 | 1.54436 / 56.03 | element 3, asphere |
| 6 | 10.819 | 4.4844 | air | asphere |
| 7 | 20.881 | 3.7713 | 1.66121 / 20.35 | element 4, asphere |
| 8 | 31.566 | d8 | air | asphere |
| 9 | -24.7294 | 2.4718 | 1.54436 / 56.03 | element 5, asphere |
| 10 | -10.7807 | d10 | air | asphere |
| 11 | infinity | 4.7075 | air | stop |
| 12 | 11.6866 | 3.6476 | 1.43875 / 94.66 | element 6 |
| 13 | -8.8436 | 0.487 | 1.883 / 39.22 | element 7 |
| 14 | 267.292 | 1.2121 | air |  |
| 15 | 116.3163 | 2.4521 | 1.60342 / 38.03 | element 8 |
| 16 | -10.3308 | 0.0498 | air |  |
| 17 | 32.7417 | 2.2208 | 1.52841 / 76.45 | element 9 |
| 18 | -14.2566 | 0.4998 | 1.72916 / 54.68 | element 10 |
| 19 | -33.5592 | d19 | air | asphere |
| 20 | 381.0956 | 0.4342 | 1.77535 / 50.31 | element 11 |
| 21 | 13.0792 | d21 | air |  |
| 22 | -11.4008 | 0.9998 | 1.48749 / 70.24 | element 12 |
| 23 | -13.9341 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 1.7672566E-04 | -1.3524715E-06 | 2.6415974E-09 | 0 |
| 6 | 0 | 7.072138E-05 | 2.3166618E-07 | -2.0733995E-08 | -7.7103234E-11 |
| 7 | 0 | -2.3354429E-04 | -1.0335805E-07 | -8.4848505E-09 | 6.0438959E-11 |
| 8 | 0 | -2.2587478E-04 | -4.8332442E-07 | 8.7439855E-09 | -2.1374773E-12 |
| 9 | 0 | -3.8825691E-04 | -4.8832035E-06 | -3.5311225E-08 | -5.5641473E-09 |
| 10 | 0 | -2.2515159E-04 | -3.6869311E-06 | 2.5756266E-08 | -3.8154995E-09 |
| 19 | 0 | 1.2915608E-04 | 7.474794E-07 | -4.5460297E-09 | 1.9541E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.26 | mm | 0.049 | printed | TABLE-US-00052 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.91 | mm | 0.0516 | printed | TABLE-US-00052 or the text next to it |
| f_2 | focal length | position 2 | 17.34 | mm | 0.0694 | printed | TABLE-US-00052 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 20.92 | mm | 0.0837 | printed | TABLE-US-00052 or the text next to it |
| f_3 | focal length | position 3 | 25.74 | mm | 0.103 | printed | TABLE-US-00052 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 30.11 | mm | 0.12 | printed | TABLE-US-00052 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
