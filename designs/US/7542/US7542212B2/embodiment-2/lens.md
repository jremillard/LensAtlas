# Zoom lens, 11 elements, 1 to 23.424 mm, f/1.9 to 3.3

- lens: US7542212B2/embodiment-2
- source: US7542212B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 23.424
- f_number: 1.9 to 3.3
- half_field_deg: 33.1 to 1.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image capture apparatus". It has 11
elements and 5 aspheric surfaces. The focal length is 1 to 23.424 mm at f/1.9 to 3.3, with a half
field of 33.1 to 1.35 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.9 | 33.1 | 0.28 | 8.2 | 2.236 | 1.479 | 0.234827 |
| 2 | 4.84 | not given | not given | 5.386 | 3.094 | 1.066 | 2.648 | 0.239126 |
| 3 | 23.424 | 3.3 | 1.35 | 8.173 | 0.307 | 3.247 | 0.468 | 0.265000 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.681 | 0.384 | 1.84666 / 23.78 | element 1 |
| 2 | 8.968 | 1.295 | 1.6968 / 55.46 | element 2 |
| 3 | -76.806 | 0.058 | air |  |
| 4 | 8.277 | 0.768 | 1.8042 / 46.5 | element 3 |
| 5 | 23.057 | d5 | air |  |
| 6 | 23.057 | 0.165 | 1.90366 / 31.32 | element 4 |
| 7 | 2.51 | 0.837 | air |  |
| 8 | -2.898 | 0.173 | 1.8042 / 46.5 | element 5 |
| 9 | 4.398 | 0.539 | 1.94595 / 17.98 | element 6 |
| 10 | -14.884 | d10 | air |  |
| 11 | infinity | 0.422 | air | stop |
| 12 | 3.159 | 1.075 | 1.58313 / 59.46 | element 7, asphere |
| 13 | 6.679 | d13 | air | asphere |
| 14 | 4.036 | 0.588 | 1.6935 / 53.2 | element 8, asphere |
| 15 | -10.484 | 0.173 | 1.92286 / 20.88 | element 9 |
| 16 | 10.504 | 0.493 | 1.48749 / 70.44 | element 10 |
| 17 | -4.017 | d17 | air | asphere |
| 18 | 89.642 | 0.384 | 1.5247 / 56.24 | element 11 |
| 19 | -36.902 | 1.152 | air | asphere |
| 20 | infinity | 0.655 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | 0 | -2.0857E-03 | 1.7016E-03 | -4.7916E-04 | 1.6591E-04 |
| 13 | 0 | 1.8399E-03 | 3.8861E-03 | -9.9923E-06 | -5.5551E-05 |
| 14 | 0 | -4.2215E-03 | 2.4951E-03 | 3.6388E-04 | -2.6067E-04 |
| 17 | 0 | 5.8959E-03 | 3.3725E-03 | -5.9961E-04 | 0 |
| 19 | 0 | 5.7963E-03 | -1.9743E-02 | 4.3171E-02 | -2.4693E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 4.84 | mm | 0.0194 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 23.424 | mm | 0.12 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
