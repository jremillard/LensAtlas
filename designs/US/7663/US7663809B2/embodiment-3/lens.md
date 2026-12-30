# Zoom lens, 6 elements, 7.71 to 22.2 mm, f/2.84 to 5.27

- lens: US7663809B2/embodiment-3
- source: US7663809B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.71 to 22.2
- f_number: 2.84 to 5.27
- half_field_deg: 32.28 to 11.79
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Digital Imaging Co., Ltd. from the patent "Compact zoom lens". It has 6
elements and 4 aspheric surfaces. The focal length is 7.71 to 22.2 mm at f/2.84 to 5.27, with a half
field of 32.28 to 11.79 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 7.71 | 2.84 | 32.28 | 14.62 | 6.2 | 4.44 | 0.937364 |
| 2 | 14.41 | 4.03 | 17.925 | 5.5 | 14.44 | 2.63 | 0.92734 |
| 3 | 22.2 | 5.27 | 11.79 | 1.09 | 21.49 | 2 | 0.934598 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 147.423 | 1 | 1.8047 / 40.9 | element 1, asphere |
| 2 | 6.739 | 1.85 | air | asphere |
| 3 | 10.59 | 1.98 | 1.84666 / 23.8 | element 2 |
| 4 | 28.703 | d4 | air |  |
| 5 | infinity | 0.34 | air | stop |
| 6 | 8.098 | 2.23 | 1.58332 / 59.1 | element 3, asphere |
| 7 | -20.059 | 0.63 | air |  |
| 8 | 13.715 | 1.83 | 1.883 / 40.8 | element 4 |
| 9 | -5.961 | 0.45 | 1.68893 / 31.2 | element 5 |
| 10 | 4.556 | d10 | air |  |
| 11 | 30.569 | 1.78 | 1.694 / 53.2 | element 6 |
| 12 | -31.572 | d12 | air | asphere |
| 13 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 140.8612 | -3.26E-05 | 2.7E-06 | -4.97E-08 | 3.22E-10 |
| 2 | -1 | 1.45E-04 | 4.9E-06 | -3.68E-08 | -1.46E-10 |
| 6 | -1 | -5.12E-04 | -8.53E-06 | -3.48E-07 | 0 |
| 12 | -8.4861 | -5.41E-07 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.71 | mm | 0.0308 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 14.41 | mm | 0.0576 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 22.2 | mm | 0.0888 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
