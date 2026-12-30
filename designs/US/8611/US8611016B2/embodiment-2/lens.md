# Zoom lens, 14 elements, 18.5399 to 87.3004 mm, f/3.60532 to 5.76901

- lens: US8611016B2/embodiment-2
- source: US8611016B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 18.5399 to 87.3004
- f_number: 3.60532 to 5.76901
- half_field_deg: 33.5303 to 6.7396
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, interchangeable lens
apparatus and camera system". It has 14 elements and 5 aspheric surfaces. The focal length is
18.5399 to 87.3004 mm at f/3.60532 to 5.76901, with a half field of 33.53 to 6.74 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d19 | d23 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.5399 | 3.60532 | 33.5303 | 1.2101 | 24.4044 | 3.1 | 16.5086 | 14.950955 |
| 2 | 40.2212 | 5.15004 | 14.7707 | 14.5172 | 11.0972 | 7.5654 | 12.0435 | 14.950631 |
| 3 | 87.3004 | 5.76901 | 6.7396 | 24.6148 | 1 | 13.0748 | 6.5339 | 14.950708 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.5539 | 1.2 | 1.84666 / 23.8 | element 1 |
| 2 | 25.4897 | 7.8281 | 1.72916 / 54.7 | element 2 |
| 3 | -1060.1452 | 0.1316 | 1.5134 / 52.9 | element 3 |
| 4 | -518.5896 | d4 | air | asphere |
| 5 | -129.0751 | 0.9 | 1.91082 / 35.2 | element 4 |
| 6 | 13.7823 | 3.4332 | air |  |
| 7 | -26.1371 | 1.2 | 1.694 / 56.3 | element 5, asphere |
| 8 | 30.867 | 0.15 | air |  |
| 9 | 24.8393 | 2.1546 | 1.94595 / 18 | element 6 |
| 10 | 2103.4699 | d10 | air |  |
| 11 | 14.4211 | 2.9081 | 1.6727 / 32.2 | element 7 |
| 12 | 58.1343 | 0.2374 | air |  |
| 13 | 18.9318 | 0.6 | 1.90366 / 31.3 | element 8 |
| 14 | 8.9748 | 3.8344 | 1.525 / 70.3 | element 9 |
| 15 | 486.0632 | 1.6173 | air | asphere |
| 16 | infinity | 3.5 | air | stop |
| 17 | 25.8268 | 2.9673 | 1.5067 / 70.5 | element 10, asphere |
| 18 | -14.816 | 0.5 | 1.80518 / 25.5 | element 11 |
| 19 | -22.7077 | d19 | air |  |
| 20 | 28.9446 | 0.6 | 1.83481 / 42.7 | element 12 |
| 21 | 11.7335 | 1.6106 | air |  |
| 22 | -32.9469 | 0.6 | 1.618 / 63.4 | element 13 |
| 23 | 94.7919 | d23 | air |  |
| 24 | 21.501 | 6.4232 | 1.525 / 70.3 | element 14 |
| 25 | -53.4424 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | 1.69282E-06 | -6.45222E-10 | -7.2584E-13 | 1.66047E-15 |
| 7 | 0 | 1.13469E-05 | -1.45516E-08 | 0 | 0 |
| 15 | 0 | 5.67011E-05 | 1.26088E-07 | 0 | 0 |
| 17 | 0 | -2.30451E-05 | 6.87297E-08 | 0 | 0 |
| 25 | 0 | 2.52997E-05 | -2.1708E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.5399 | mm | 0.0742 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 40.2212 | mm | 0.161 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 87.3004 | mm | 0.349 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 14.95 | mm | 0.0598 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 33.5303 deg, position 1 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |
| ih_2 | image height of the chief ray, magnitude | 14.7707 deg, position 2 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |
| ih_3 | image height of the chief ray, magnitude | 6.7396 deg, position 3 | 10.815 | mm | 0.216 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
