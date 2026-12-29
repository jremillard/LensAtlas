# Zoom lens, 6 elements, 29.06 to 78.74 mm, f/4.6 to 12.5

- lens: US6333824B1/embodiment-6
- source: US6333824B1
- example: Embodiment 6, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.06 to 78.74
- f_number: 4.6 to 12.5
- half_field_deg: 30.5 to 12.36
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Zoom lens system consisting of two lens
units". It has 6 elements and 2 aspheric surfaces. The focal length is 29.06 to 78.74 mm at f/4.6 to
12.5, with a half field of 30.5 to 12.36 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 |
|---|---|---|---|---|---|
| 1 | 29.06 | 4.6 | 30.5 | 8.5827 | 8.978896 |
| 2 | 47.36 | 7.5 | 19.96 | 4 | 26.235686 |
| 3 | 78.74 | 12.5 | 12.36 | 1.1 | 55.829903 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 109.9819 | 1.5 | 1.8061 / 40.73 | element 1 |
| 2 | 31.3706 | 2.7229 | air | asphere |
| 3 | 63.3271 | 1.2 | 1.72342 / 37.95 | element 2 |
| 4 | 12.8633 | 5.4781 | 1.58913 / 61.14 | element 3 |
| 5 | -9.3805 | 0.8 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -44.4226 | 0.25 | 1.5254 / 51.81 | element 4, asphere |
| 8 | -66.3064 | 1.8331 | 1.61293 / 36.99 | element 5 |
| 9 | -23.6902 | 3.896 | air |  |
| 10 | -8.0849 | 1.3 | 1.741 / 52.64 | element 6 |
| 11 | -38.1219 | d11 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 14.1468 | 1.9033E-04 | 6.9992E-06 | -2.6338E-07 | 1.112E-08 |
| 7 | -22.2132 | 1.1104E-04 | 2.1749E-06 | -9.3544E-09 | 1.2157E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.06 | mm | 0.116 | printed | lens table of Embodiment 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.97909 | mm | 0.0359 | printed | lens table of Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 47.36 | mm | 0.189 | printed | lens table of Embodiment 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 26.23582 | mm | 0.105 | printed | lens table of Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 78.74 | mm | 0.315 | printed | lens table of Embodiment 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 55.83008 | mm | 0.223 | printed | lens table of Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
