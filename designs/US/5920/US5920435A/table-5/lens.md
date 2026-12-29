# Zoom lens, 18 elements, 72.1 to 174.59 mm, f/4.46 to 5.8

- lens: US5920435A/table-5
- source: US5920435A
- example: Table 5, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 174.59
- f_number: 4.46 to 5.8
- half_field_deg: 16.7 to 6.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 72.1 to 174.59 mm at f/4.46 to 5.8, with a half field of 16.7 to
6.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 23.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d17 | d22 | d33 |
|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.46 | 16.7 | 2.07229 | 40.49327 | 51.779979 |
| 2 | 105 | 4.98 | 11.45 | 8.99829 | 24.78764 | 60.558486 |
| 3 | 174.59 | 5.8 | 6.9 | 16.40685 | 2.72357 | 75.212578 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 99.3894 | 2.5 | 1.86074 / 23.01 | element 1 |
| 2 | 46.6385 | 3.7 | air |  |
| 3 | 80.5978 | 8.2 | 1.86074 / 23.01 | element 2 |
| 4 | -133.6957 | 0.1 | air |  |
| 5 | 275.4711 | 1.8 | 1.6172 / 54.01 | element 3 |
| 6 | 44.016 | 9.9 | air |  |
| 7 | -47.9935 | 1.8 | 1.80384 / 33.89 | element 4 |
| 8 | -204.3786 | 0.1 | air |  |
| 9 | 81.013 | 3.9 | 1.69895 / 30.04 | element 5 |
| 10 | 244.678 | 1.99556 | air |  |
| 11 | 98.8593 | 4.7 | 1.74443 / 49.52 | element 6 |
| 12 | -179.1193 | 0.1 | air |  |
| 13 | 127.3209 | 1.8 | 1.78472 / 25.8 | element 7 |
| 14 | 34.4951 | 6.9 | 1.64 / 60.03 | element 8 |
| 15 | -651.2001 | 0.1 | air |  |
| 16 | 72.0354 | 3.5 | 1.6968 / 55.6 | element 9 |
| 17 | 260.0235 | d17 | air |  |
| 18 | -518.6393 | 1.6 | 1.80411 / 46.54 | element 10 |
| 19 | 22.2992 | 5.2 | 1.80458 / 25.5 | element 11 |
| 20 | 86.4079 | 2 | air |  |
| 21 | -102.2451 | 1.6 | 1.80411 / 46.54 | element 12 |
| 22 | 102.2451 | d22 | air |  |
| 23 | infinity | 1 | air | stop |
| 24 | 277.7932 | 3.4 | 1.6968 / 55.6 | element 13 |
| 25 | -76.046 | 0.1 | air |  |
| 26 | 29.0602 | 6.8 | 1.48749 / 70.41 | element 14 |
| 27 | -39.2003 | 1.4 | 1.80384 / 33.89 | element 15 |
| 28 | 39.2003 | 4.8 | 1.48749 / 70.41 | element 16 |
| 29 | 3998.0265 | 13.4 | air |  |
| 30 | 480.0183 | 5.3 | 1.74077 / 27.63 | element 17 |
| 31 | -43.8032 | 16.7 | air |  |
| 32 | -24.1714 | 1.4 | 1.80411 / 46.54 | element 18 |
| 33 | -82.9678 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | lens table of Table 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 51.77942 | mm | 0.207 | printed | lens table of Table 5 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Table 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.5577 | mm | 0.242 | printed | lens table of Table 5 in text.md |
| f_3 | focal length | position 3 | 174.59 | mm | 0.698 | printed | lens table of Table 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 75.21136 | mm | 0.301 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
