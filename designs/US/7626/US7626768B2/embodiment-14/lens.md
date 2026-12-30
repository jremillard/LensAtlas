# Zoom lens, 8 elements, 6.57 to 18.74 mm, f/1.96 to 3.87

- lens: US7626768B2/embodiment-14
- source: US7626768B2
- example: Embodiment 14, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.57 to 18.74
- f_number: 1.96 to 3.87
- half_field_deg: 35.77 to 13.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 8 elements and 6 aspheric surfaces. The focal length is 6.57 to 18.74 mm at f/1.96 to 3.87, with
a half field of 35.77 to 13.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 6.57 | 1.96 | 35.765 | 9.87 | 2.33 | 0.8 | 0.49119 |
| 2 | 11.09 | 2.67 | 22.495 | 4.64 | 3.27 | 3.09 | 0.478877 |
| 3 | 18.74 | 3.87 | 13.595 | 1.4 | 4.8 | 6.52 | 0.468701 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.088 | 0.72 | 1.80139 / 45.45 | element 1, asphere |
| 2 | 10.76 | 1.68 | air | asphere |
| 3 | 38.575 | 1.32 | 1.9068 / 21.2 | element 2 |
| 4 | -42.703 | 0.8 | air |  |
| 5 | -13.194 | 0.6 | 1.694 / 56.3 | element 3 |
| 6 | 19.949 | d6 | air |  |
| 7 | 7.492 | 1.97 | 1.497 / 81.61 | element 4 |
| 8 | -29.304 | 0.1 | air |  |
| 9 | 8.036 | 1.42 | 1.497 / 81.61 | element 5, asphere |
| 10 | 148.276 | 1.65 | air | asphere |
| 11 | 19.507 | 0.6 | 1.94595 / 17.98 | element 6 |
| 12 | 8.199 | 3.09 | air |  |
| 13 | 6.795 | 1.46 | 1.5927 / 35.45 | element 7 |
| 14 | 40.999 | d14 | air |  |
| 15 | -9.861 | 1.2 | 1.7433 / 49.33 | element 8, asphere |
| 16 | -99.988 | d16 | air | asphere |
| 17 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 18 | infinity | 0.64 | air |  |
| 19 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 1.0157E-03 | -2.4113E-05 | 3.68148E-07 | -5.16203E-10 | -2.5529E-12 |
| 2 | 0 | 1.05848E-03 | -1.21429E-05 | -2.28661E-07 | 1.0121E-08 | 2.10694E-10 |
| 9 | 0 | -8.7138E-04 | -4.11912E-05 | -2.00496E-06 | -8.00461E-08 | 0 |
| 10 | 0 | -4.73025E-04 | -4.68723E-05 | -1.46586E-06 | -1.85909E-08 | 0 |
| 15 | 0 | -8.22096E-03 | 1.04367E-04 | 9.03387E-06 | -9.34746E-07 | 5.9347E-08 |
| 16 | 0 | -6.40932E-03 | 3.0487E-04 | -9.58281E-06 | 2.27246E-07 | -1.47484E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.57 | mm | 0.0263 | printed | lens table of Embodiment 14 in text.md |
| f_2 | focal length | position 2 | 11.09 | mm | 0.0444 | printed | lens table of Embodiment 14 in text.md |
| f_3 | focal length | position 3 | 18.74 | mm | 0.075 | printed | lens table of Embodiment 14 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
