# Zoom lens, 18 elements, 24.7 to 116.7 mm, f/4.1

- lens: US8238040B2/table-1
- source: US8238040B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 24.7 to 116.7
- f_number: 4.1
- half_field_deg: 42.75 to 10.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom optical system, optical apparatus equipped
with zoom optical system and method for manufacturing zoom optical system". It has 18 elements and 4
aspheric surfaces. The focal length is 24.7 to 116.7 mm at f/4.1, with a half field of 42.75 to 10.2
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

| position | focal length | F-number | half field (deg) | d5 | d14 | d24 | d30 |
|---|---|---|---|---|---|---|---|
| 1 | 24.7 | 4.1 | 42.75 | 2.2 | 20.6 | 9.7 | 34.407991 |
| 2 | 49.8 | 4.1 | 22.9 | 20.1 | 9.1 | 3.8 | 53.519123 |
| 3 | 116.7 | 4.1 | 10.2 | 42.7 | 1 | 1 | 78.584011 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 433.338 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 106.2717 | 7.5 | 1.603 / 65.47 | element 2 |
| 3 | -488.5544 | 0.2 | air |  |
| 4 | 61.7947 | 6.1 | 1.816 / 46.63 | element 3 |
| 5 | 157.8314 | d5 | air |  |
| 6 | 172.2219 | 0.2 | 1.55389 / 38.09 | element 4, asphere |
| 7 | 108.7589 | 1.5 | 1.83481 / 42.72 | element 5 |
| 8 | 16.828 | 7 | air |  |
| 9 | -32.9635 | 1.1 | 1.83481 / 42.72 | element 6 |
| 10 | 90.39 | 0.1 | air |  |
| 11 | 49.7564 | 5 | 1.84666 / 23.78 | element 7 |
| 12 | -28.7288 | 1 | air |  |
| 13 | -21.6635 | 1.1 | 1.83481 / 42.72 | element 8 |
| 14 | -59.2704 | d14 | air | asphere |
| 15 | infinity | 0.2 | air | stop |
| 16 | 83.5572 | 3.5 | 1.755 / 52.29 | element 9 |
| 17 | -63.1465 | 0.2 | air |  |
| 18 | 37.9829 | 6.5 | 1.603 / 65.47 | element 10 |
| 19 | -29.174 | 1.5 | 1.84666 / 23.78 | element 11 |
| 20 | -154.4508 | 2.4 | air |  |
| 21 | -50 | 0.1 | 1.55389 / 38.09 | element 12, asphere |
| 22 | -50 | 2.9 | 1.84666 / 23.78 | element 13 |
| 23 | -24.2674 | 1.5 | 1.795 / 45.3 | element 14 |
| 24 | 1552.3648 | d24 | air |  |
| 25 | 37.1161 | 1.5 | 1.85026 / 32.35 | element 15 |
| 26 | 23.1455 | 6 | 1.59319 / 67.87 | element 16 |
| 27 | -70.725 | 6.3 | air |  |
| 28 | 293.8058 | 5 | 1.49782 / 82.56 | element 17 |
| 29 | -29.7266 | 2 | 1.76546 / 46.73 | element 18 |
| 30 | -147.4982 | d30 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 98 | 7.2408E-06 | -1.8956E-08 | 5.6134E-11 | -1.007E-13 |
| 14 | 0 | -8.9047E-07 | -8.4549E-09 | 2.4312E-11 | 0 |
| 21 | 0 | 5.7687E-06 | 4.968E-09 | 0 | 0 |
| 30 | 0 | 1.2876E-05 | 1.5761E-08 | -2.4246E-11 | 1.2515E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.7 | mm | 0.0988 | printed | lens table of Table 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 34.3 | mm | 0.137 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 49.8 | mm | 0.199 | printed | lens table of Table 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 53.3 | mm | 0.213 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 116.7 | mm | 0.467 | printed | lens table of Table 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 78.4 | mm | 0.314 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_2` (calculated 53.5191). The
  patent means something else, or the number was misread.
