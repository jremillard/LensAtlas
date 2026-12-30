# Zoom lens, 18 elements, 72.05 to 174.6 mm, f/4.45 to 5.81

- lens: US5920435A/table-7
- source: US5920435A
- example: Table 7, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 72.05 to 174.6
- f_number: 4.45 to 5.81
- half_field_deg: 16.65 to 6.9
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 18 elements with spherical
surfaces only. The focal length is 72.05 to 174.6 mm at f/4.45 to 5.81, with a half field of 16.65
to 6.9 degrees. The table gives 3 positions.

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
| 1 | 72.05 | 4.45 | 16.65 | 2.7 | 43.91 | 50.619568 |
| 2 | 105 | 5.01 | 11.4 | 10.73027 | 26.44398 | 60.054995 |
| 3 | 174.6 | 5.81 | 6.9 | 20.52761 | 2.65425 | 74.047165 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.0624 | 2.5 | 1.7847 / 26.05 | element 1 |
| 2 | 44.3511 | 3.6 | air |  |
| 3 | 78.0116 | 8.2 | 1.80458 / 25.5 | element 2 |
| 4 | -138.0643 | 0.1 | air |  |
| 5 | 206.1362 | 1.8 | 1.64 / 60.03 | element 3 |
| 6 | 43.1948 | 10.1 | air |  |
| 7 | -49.195 | 1.8 | 1.80384 / 33.89 | element 4 |
| 8 | -267.1119 | 0.1 | air |  |
| 9 | 80.6103 | 3.7 | 1.74 / 28.19 | element 5 |
| 10 | 246.9456 | 2.63 | air |  |
| 11 | 84.8796 | 4.5 | 1.77278 / 49.45 | element 6 |
| 12 | -280.3481 | 0.1 | air |  |
| 13 | 101.6075 | 1.8 | 1.74 / 28.19 | element 7 |
| 14 | 34.993 | 7.6 | 1.49782 / 82.52 | element 8 |
| 15 | -238.623 | 0.1 | air |  |
| 16 | 72.6182 | 3.5 | 1.64 / 60.03 | element 9 |
| 17 | 185.8599 | d17 | air |  |
| 18 | -1893.6103 | 1.4 | 1.77278 / 49.45 | element 10 |
| 19 | 30.249 | 3.9 | 1.80458 / 25.5 | element 11 |
| 20 | 99.9829 | 1.8 | air |  |
| 21 | -89.5 | 1.4 | 1.6968 / 55.6 | element 12 |
| 22 | 89.5 | d22 | air |  |
| 23 | infinity | 1 | air | stop |
| 24 | 147.69 | 3.2 | 1.64 / 60.03 | element 13 |
| 25 | -67.3328 | 0.1 | air |  |
| 26 | 29.1657 | 7.1 | 1.48749 / 70.41 | element 14 |
| 27 | -38.135 | 1.4 | 1.80384 / 33.89 | element 15 |
| 28 | 38.135 | 3.1 | 1.48749 / 70.41 | element 16 |
| 29 | 127.1342 | 15.6 | air |  |
| 30 | 411.4923 | 3.7 | 1.74 / 28.19 | element 17 |
| 31 | -40.2846 | 15.65 | air |  |
| 32 | -24.4631 | 1.4 | 1.79668 / 45.37 | element 18 |
| 33 | -102.6504 | d33 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.05 | mm | 0.288 | printed | lens table of Table 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 50.62048 | mm | 0.202 | printed | lens table of Table 7 in text.md |
| f_2 | focal length | position 2 | 105 | mm | 0.42 | printed | lens table of Table 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 60.05622 | mm | 0.24 | printed | lens table of Table 7 in text.md |
| f_3 | focal length | position 3 | 174.6 | mm | 0.698 | printed | lens table of Table 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 74.04862 | mm | 0.296 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
