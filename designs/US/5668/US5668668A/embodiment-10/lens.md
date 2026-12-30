# Zoom lens, 10 elements, 25.85 to 48.8 mm, f/3.59 to 4.82

- lens: US5668668A/embodiment-10
- source: US5668668A
- example: Embodiment 10, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 25.85 to 48.8
- f_number: 3.59 to 4.82
- half_field_deg: 41.18 to 23.59
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens with five lens groups". It has 10
elements and one aspheric surface. The focal length is 25.85 to 48.8 mm at f/3.59 to 4.82, with a
half field of 41.18 to 23.59 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 25.85 | 3.59 | 41.18 | 26.10426 | 3.47119 | 6.72166 | 38.041302 |
| 2 | 35 | 4.06 | 31.525 | 12.71992 | 9.09754 | 14.47964 | 38.0414 |
| 3 | 48.8 | 4.82 | 23.585 | 1.58658 | 8.05943 | 26.6511 | 38.041564 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.9136 | 2.25 | 1.64 / 60 | element 1 |
| 2 | 14.8847 | 8 | air | asphere |
| 3 | 57.9384 | 1.44 | 1.6968 / 55.6 | element 2 |
| 4 | 21.4272 | 4.14 | air |  |
| 5 | 22.6601 | 3.6 | 1.73038 / 25.5 | element 3 |
| 6 | 39.3975 | d6 | air |  |
| 7 | 141.9564 | 2.2 | 1.59319 / 67.9 | element 4 |
| 8 | -30.3117 | 0.37 | air |  |
| 9 | -34.146 | 0.9 | 1.7847 / 26.1 | element 5 |
| 10 | -51.9266 | d10 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 19.2304 | 2.6394 | 1.66755 / 42 | element 6 |
| 13 | 69.8977 | 1.9603 | air |  |
| 14 | -42.4063 | 5.5739 | 1.75692 / 31.6 | element 7 |
| 15 | 25.3216 | 1.1 | air |  |
| 16 | 138.5052 | 3.1182 | 1.53996 / 59.6 | element 8 |
| 17 | -22.6525 | 2.8 | air |  |
| 18 | -83.5118 | 2.3534 | 1.5186 / 70 | element 9 |
| 19 | -30.5445 | d19 | air |  |
| 20 | -21.7666 | 1.7864 | 1.5168 / 64.1 | element 10 |
| 21 | -25.1077 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A8 | A10 |
|---|---|---|---|
| 2 | -0.2751 | 3.6018E-11 | -1.8653E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 25.85 | mm | 0.103 | printed | lens table of Embodiment 10 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 10 in text.md |
| f_3 | focal length | position 3 | 48.8 | mm | 0.195 | printed | lens table of Embodiment 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
