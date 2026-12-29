# Zoom lens, 10 elements, 6.7 to 50.44 mm, f/1.44 to 2.11

- lens: US5189558A/embodiment-15
- source: US5189558A
- example: Embodiment 15, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 50.44
- f_number: 1.44 to 2.11
- half_field_deg: 25.2 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 10 elements and 2 aspheric surfaces. The focal length is 6.7 to 50.44 mm at f/1.44
to 2.11, with a half field of 25.2 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d19 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 1.44 | 25.2 | 0.7 | 18.161 | 4.709 | 2.718 | 0.010127 |
| 2 | 18.383 | not given | not given | 10.89 | 7.971 | 2.563 | 4.864 | 0.010411 |
| 3 | 50.44 | 2.11 | 3.6 | 18.161 | 0.7 | 6.507 | 0.92 | 0.011242 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.1109 | 1.3 | 1.84666 / 23.78 | element 1 |
| 2 | 28.897 | 4.8 | 1.56873 / 63.16 | element 2 |
| 3 | -92.8429 | 0.15 | air |  |
| 4 | 20.7944 | 3.45 | 1.60311 / 60.7 | element 3 |
| 5 | 51.724 | d5 | air |  |
| 6 | 100.5677 | 0.9 | 1.72 / 50.25 | element 4 |
| 7 | 9.0549 | 3.2 | air |  |
| 8 | -11.5198 | 0.8 | 1.60311 / 60.7 | element 5 |
| 9 | 12.5374 | 2 | 1.84666 / 23.78 | element 6 |
| 10 | 73.5525 | d10 | air |  |
| 11 | 14.7025 | 3.3 | 1.6968 / 55.52 | element 7, asphere |
| 12 | -55.8822 | 1 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 9.4162 | 2.6 | 1.6968 / 55.52 | element 8 |
| 15 | 30.8448 | 0.7 | air |  |
| 16 | -32.905 | 0.8 | 1.84666 / 23.78 | element 9 |
| 17 | 10.4169 | d17 | air |  |
| 18 | 10.1889 | 3.6 | 1.56873 / 63.16 | element 10, asphere |
| 19 | -14.9311 | d19 | air |  |
| 20 | infinity | 1 | 1.51633 / 64.15 |  |
| 21 | infinity | 5.86 | 1.54771 / 62.83 |  |
| 22 | infinity | 1.21 | air |  |
| 23 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0 | 1.8511E-05 | -1.0252E-06 | 1.3963E-08 |
| 18 | 0 | -3.7628E-04 | 4.7003E-07 | -2.4529E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 15 in text.md |
| f_2 | focal length | position 2 | 18.383 | mm | 0.0735 | printed | lens table of Embodiment 15 in text.md |
| f_3 | focal length | position 3 | 50.44 | mm | 0.202 | printed | lens table of Embodiment 15 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
