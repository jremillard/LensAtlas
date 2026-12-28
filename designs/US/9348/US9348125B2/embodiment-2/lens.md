# Zoom lens, 13 elements, 1 to 2.708 mm, f/2.91

- lens: US9348125B2/embodiment-2
- source: US9348125B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 2.708
- f_number: 2.91
- half_field_deg: 43.97 to 17.38
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Zoom lens
system, interchangeable lens apparatus and camera system". It has 13 elements and 6 aspheric
surfaces. The focal length is 1 to 2.708 mm at f/2.91, with a half field of 43.97 to 17.38 degrees.
The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d16 | d21 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1.0001 | 2.9144 | 43.9743 | 2.2573 | 0.0836 | 0.1236 | 0.3353 | 0.1432 | 0.4669 | 0.5128 |
| 2 | 1.6453 | 2.91344 | 27.8205 | 0.8438 | 0.1461 | 0.2107 | 0.1856 | 0.1055 | 0.4093 | 0.9968 |
| 3 | 2.7085 | 2.91481 | 17.3804 | 0.0801 | 0.3631 | 0.1393 | 0.04 | 0.1189 | 0.8854 | 1.1693 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.2286 | 0.1002 | 1.713 / 53.9 | element 1 |
| 2 | 1.2135 | 0.4761 | air |  |
| 3 | -30.1797 | 0.0801 | 1.5176 / 63.5 | element 2, asphere |
| 4 | 4.2254 | 0.0356 | air | asphere |
| 5 | 6.2692 | 0.1424 | 1.84666 / 23.8 | element 3 |
| 6 | -53.1103 | d6 | air |  |
| 7 | 2.373 | 0.1611 | 1.8042 / 46.5 | element 4 |
| 8 | -26.8247 | 0.008 | air |  |
| 9 | 1.3536 | 0.0481 | 1.68893 / 31.2 | element 5 |
| 10 | 0.8738 | 0.429 | 1.59282 / 68.6 | element 6 |
| 11 | -6.1966 | d11 | air |  |
| 12 | -4.3541 | 0.0401 | 1.71736 / 29.5 | element 7 |
| 13 | 20.7919 | d13 | air |  |
| 14 | infinity | 0.0825 | air | stop |
| 15 | -3.8149 | 0.0401 | 1.5176 / 63.5 | element 8, asphere |
| 16 | 1.7944 | d16 | air |  |
| 17 | 1.1317 | 0.0321 | 1.80518 / 25.5 | element 9 |
| 18 | 0.7629 | 0.2238 | 1.59282 / 68.6 | element 10 |
| 19 | -4.6008 | 0.008 | air |  |
| 20 | 2.3733 | 0.0401 | 1.5176 / 63.5 | element 11, asphere |
| 21 | 3.1758 | d21 | air |  |
| 22 | -72.2181 | 0.0401 | 1.80998 / 40.9 | element 12, asphere |
| 23 | 1.3771 | d23 | air | asphere |
| 24 | 2.8856 | 0.1367 | 1.84666 / 23.8 | element 13 |
| 25 | -88.3422 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -1.15331E-01 | 2.22733E-01 | -1.43103E-01 | 2.08479E-02 |
| 4 | 0 | -1.35636E-01 | 2.19415E-01 | -1.57394E-01 | 1.68502E-02 |
| 15 | 0 | 7.41893E-02 | -7.75996E-02 | 0 | 0 |
| 20 | 0 | -3.9663E-01 | 3.54999E-01 | -3.13787E+00 | 7.09576E+00 |
| 22 | 0 | -2.98026E-01 | 7.7688E-02 | 0 | 0 |
| 23 | 0 | -2.9443E-01 | 7.0235E-02 | 7.07732E-01 | -1.57609E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.0001 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 43.9743 deg, position 1 | 0.867 | mm | 0.0173 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 1.6453 | mm | 0.00658 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 2.7085 | mm | 0.0108 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
