# Zoom lens, 13 elements, 7.52 to 60 mm, f/2

- lens: US5966245A/embodiment-3
- source: US5966245A
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.52 to 60
- f_number: 2
- half_field_deg: 29.55 to 3.65
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system". It has 13 elements and
3 aspheric surfaces. The focal length is 7.52 to 60 mm at f/2, with a half field of 29.55 to 3.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), the Abbe number at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d23 | d27 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.52 | 2 | 29.55 | 1.5 | 39.842 | 3.039 | 0.1 | 4.500224 |
| 2 | 20 | 2 | 11 | 22.83 | 18.512 | 1.601 | 1.535 | 4.505609 |
| 3 | 60 | 2 | 3.65 | 39.341 | 2 | 1.713 | 1.423 | 4.506988 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 137.6711 | 1.8 | 1.84281 / 21 | element 1 |
| 2 | 66.4571 | 5.6 | 1.57098 / 71.3 | element 2 |
| 3 | -271.6983 | 0.1 | air |  |
| 4 | 48.4907 | 4 | 1.75844 / 52.33 | element 3 |
| 5 | 131.0602 | d5 | air |  |
| 6 | 126.7542 | 1 | 1.62032 / 63.39 | element 4 |
| 7 | 15.7517 | 6.9076 | air |  |
| 8 | -49.1898 | 1 | 1.57098 / 71.3 | element 5 |
| 9 | 49.7962 | 0.2 | air |  |
| 10 | 25.1187 | 2 | 1.85504 / 23.78 | element 6 |
| 11 | 92.7708 | 2.9512 | air |  |
| 12 | -31.6994 | 2 | 1.62032 / 63.39 | element 7 |
| 13 | 85.3332 | d13 | air |  |
| 14 | infinity | 1.1 | air | stop |
| 15 | 22.2995 | 4.1553 | 1.57098 / 71.3 | element 8, asphere |
| 16 | -20.1628 | 1.0629 | air | asphere |
| 17 | -15.8936 | 1 | 1.82017 / 46.62 | element 9 |
| 18 | -79.7583 | d18 | air |  |
| 19 | 62.6218 | 3.7459 | 1.82017 / 46.62 | element 10 |
| 20 | -31.3011 | 0.1 | air |  |
| 21 | 18.4299 | 1 | 1.81264 / 25.43 | element 11 |
| 22 | 10.3448 | 4.9146 | 1.62032 / 63.39 | element 12 |
| 23 | -169.8183 | d23 | air |  |
| 24 | 9.5808 | 1.4502 | 1.69417 / 31.08 | element 13, asphere |
| 25 | 6.0393 | 5.3543 | air |  |
| 26 | infinity | 5 | 1.51825 / 64.15 |  |
| 27 | infinity | d27 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 15 | 0 | -4.541E-05 | 1.0984E-08 | -1.5415E-09 |
| 16 | -1 | -1.7051E-05 | -3.3448E-11 | -2.1172E-09 |
| 24 | 0 | -4.4752E-08 | -1.427E-08 | -3.9118E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.52 | mm | 0.0301 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 20 | mm | 0.08 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 60 | mm | 0.24 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
