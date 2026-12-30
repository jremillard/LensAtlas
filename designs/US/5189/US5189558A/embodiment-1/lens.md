# Zoom lens, 9 elements, 8.76 to 65.96 mm, f/2 to 2.6

- lens: US5189558A/embodiment-1
- source: US5189558A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.76 to 65.96
- f_number: 2 to 2.6
- half_field_deg: 25.1 to 3.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 9 elements and 2 aspheric surfaces. The focal length is 8.76 to 65.96 mm at f/2 to
2.6, with a half field of 25.1 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent marks the conic by P = 1 + K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.76 | 2 | 25.1 | 1 | 15.916 | 6.391 | 7.067 | 0.0099588 |
| 2 | 24.04 | not given | not given | 9.497 | 7.42 | 3.5 | 9.958 | 0.009293712 |
| 3 | 65.96 | 2.6 | 3.6 | 15.916 | 1 | 11.458 | 2 | 0.01085851 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.4795 | 1 | 1.80518 / 25.43 | element 1 |
| 2 | 23.9639 | 5.6 | 1.60311 / 60.7 | element 2 |
| 3 | -71.1147 | 0.15 | air |  |
| 4 | 17.8414 | 3.8 | 1.60311 / 60.7 | element 3 |
| 5 | 33.3216 | d5 | air |  |
| 6 | 37.2001 | 1.1026 | 1.6968 / 55.52 | element 4 |
| 7 | 7.334 | 2 | air |  |
| 8 | -10.3299 | 1 | 1.6968 / 55.52 | element 5 |
| 9 | 9.5724 | 2 | 1.80518 / 25.43 | element 6 |
| 10 | 469.3178 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 7.9854 | 3.5 | 1.6968 / 55.52 | element 7, asphere |
| 13 | -37.1999 | 1.8644 | air |  |
| 14 | 42.6275 | 1.2104 | 1.80518 / 25.43 | element 8 |
| 15 | 6.7517 | d15 | air |  |
| 16 | 10.1365 | 3.3 | 1.56384 / 60.69 | element 9, asphere |
| 17 | -33.5763 | d17 | air |  |
| 18 | infinity | 5.1 | 1.54771 / 62.83 | filter or cover plate |
| 19 | infinity | 1.21 | air |  |
| 20 | infinity | 0.6 | 1.48749 / 70.2 | filter or cover plate |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -2.5435E-04 | -1.44404E-06 | -4.6594E-08 |
| 16 | 0 | -2.2509E-04 | 3.53E-06 | -9.1309E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.76 | mm | 0.035 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 24.04 | mm | 0.0962 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 65.96 | mm | 0.264 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space behind surface 3 is printed 1.1500. With it the three focal lengths are 8.94, 24.65 and
  69.66 instead of 8.76, 24.04 and 65.96, and the image moves. With 0.15, the value of the other
  examples, all three come out and the image keeps its place. It is used here.
- The power of ten of A6 of surface 12 is damaged in the text (0.144404 x 10^|5). It is read as
  10^-5.
- The table was read by an AI from the text of the patent and traced before it was taken.
