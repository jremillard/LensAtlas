# Zoom lens, 12 elements, 30.9 to 147.833 mm, f/4.28 to 11

- lens: US5748383A/embodiment-1
- source: US5748383A
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 30.9 to 147.833
- f_number: 4.28 to 11
- half_field_deg: 36.25 to 8.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 12
elements and 2 aspheric surfaces. The focal length is 30.9 to 147.833 mm at f/4.28 to 11, with a
half field of 36.25 to 8.15 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d11 | d16 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.8998 | 4.28 | 36.25 | 1.3329 | 7.2489 | 3.4992 | 18.1965 | 7.619083 |
| 2 | 60.588 | 6.63 | 19.09 | 11.7434 | 3.9698 | 4.1256 | 10.4219 | 27.18432 |
| 3 | 109.0585 | 9.27 | 10.93 | 22.1481 | 2.0599 | 4.9212 | 4.7835 | 51.92435 |
| 4 | 147.8331 | 11 | 8.15 | 27.2882 | 1.8177 | 5.2106 | 1.8177 | 70.06264 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.5078 | 5.4529 | 1.48749 / 70.45 | element 1 |
| 2 | -55.2266 | 1.3329 | 1.84666 / 23.83 | element 2 |
| 3 | -113.7644 | d3 | air |  |
| 4 | -74.5157 | 0.9694 | 1.8042 / 46.51 | element 3 |
| 5 | 14.7591 | 3.4674 | air |  |
| 6 | 19.1638 | 4.2412 | 1.71736 / 29.5 | element 4 |
| 7 | -21.9421 | 0.9694 | 1.835 / 42.97 | element 5 |
| 8 | 96.1461 | d8 | air |  |
| 9 | 139.1311 | 1.8176 | 1.6228 / 56.93 | element 6 |
| 10 | -25.7861 | 1.2118 | air |  |
| 11 | infinity | d11 | air | stop |
| 12 | -13.4641 | 2.4235 | 1.48749 / 70.45 | element 7 |
| 13 | -11.1444 | 0.9694 | 1.84666 / 23.83 | element 8 |
| 14 | -25.4463 | 0.1212 | air |  |
| 15 | 50.7008 | 3.0294 | 1.5168 / 64.2 | element 9, asphere |
| 16 | -12.5596 | d16 | air | asphere |
| 17 | -79.9123 | 3.1162 | 1.80518 / 25.46 | element 10 |
| 18 | -23.2642 | 0.1212 | air |  |
| 19 | -53.8623 | 1.2118 | 1.7725 / 49.61 | element 11 |
| 20 | 186.7832 | 5.2044 | air |  |
| 21 | -14.3495 | 1.4541 | 1.835 / 42.97 | element 12 |
| 22 | -63.8978 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.6042 | 4.7314E-06 | -3.61077E-07 | -5.45939E-09 | 2.94834E-10 |
| 16 | -0.2817 | 5.14723E-05 | 1.96845E-07 | -1.73463E-08 | 3.96586E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8998 | mm | 0.124 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 60.588 | mm | 0.242 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 109.0585 | mm | 0.436 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 147.8331 | mm | 0.591 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.5734 | mm | 0.0303 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.0734 | mm | 0.108 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 51.7002 | mm | 0.207 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 69.7402 | mm | 0.279 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `bf_1`
  (calculated 7.61908), `bf_2` (calculated 27.1843), `bf_3` (calculated 51.9243), `bf_4` (calculated
  70.0626). The patent means something else, or the number was misread.
- Bf: the printed focal lengths and back focus are 0.2 to 0.5 % smaller than calculated at every
  position, so one of the printed values of the table is probably a misprint. It was not found.
