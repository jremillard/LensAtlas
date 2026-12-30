# Zoom lens, 11 elements, 28.3 to 49.8 mm, f/3.3 to 5.1

- lens: US5666229A/embodiment-28
- source: US5666229A
- example: Embodiment 28, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 28.3 to 49.8
- f_number: 3.3 to 5.1
- half_field_deg: 28.1 to 23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements and one aspheric surface. The focal length is 28.3 to 49.8 mm at f/3.3 to 5.1, with a half
field of 28.1 to 23 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.3 | 3.3 | 28.1 | 1.8837 | 3.1101 | 1.2558 | 6.7027 | 7.595101 |
| 2 | 49.8 | 5.1 | 23 | 6.3575 | 2.5346 | 1.8314 | 3.0018 | 22.57671 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.7609 | 1.256 | 1.80518 / 25.35 | element 1 |
| 2 | 19.2931 | 1.256 | air |  |
| 3 | 15.9288 | 5.022 | 1.62041 / 60.14 | element 2 |
| 4 | 96.4898 | d4 | air |  |
| 5 | -126.7035 | 1.256 | 1.713 / 53.93 | element 3 |
| 6 | 11.6539 | 2.888 | 1.80518 / 25.35 | element 4 |
| 7 | 40.0308 | 1.507 | air |  |
| 8 | -22.6318 | 1.256 | 1.79668 / 45.37 | element 5 |
| 9 | 173.2295 | d9 | air |  |
| 10 | 24.6449 | 1.758 | 1.58913 / 61.09 | element 6, asphere |
| 11 | -25.219 | d11 | air |  |
| 12 | infinity | 1.884 | air | stop |
| 13 | 66.7317 | 3.516 | 1.5186 / 69.98 | element 7 |
| 14 | -7.064 | 1.507 | 1.80518 / 25.35 | element 8 |
| 15 | -10.3655 | d15 | air |  |
| 16 | -25.1345 | 2.637 | 1.80518 / 25.35 | element 9 |
| 17 | -13.6624 | 0.126 | air |  |
| 18 | -21.2807 | 1.256 | 1.84042 / 43.35 | element 10 |
| 19 | -77.5442 | 4.096 | air |  |
| 20 | -9.4077 | 1.507 | 1.713 / 53.93 | element 11 |
| 21 | -48.4592 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 10 | -1 | -1.413E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.3 | mm | 0.113 | printed | lens table of Embodiment 28 in text.md |
| f_2 | focal length | position 2 | 49.8 | mm | 0.199 | printed | lens table of Embodiment 28 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
