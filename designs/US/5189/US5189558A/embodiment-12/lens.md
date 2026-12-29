# Zoom lens, 10 elements, 6.7 to 50.44 mm, f/1.43 to 2.26

- lens: US5189558A/embodiment-12
- source: US5189558A
- example: Embodiment 12, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.7 to 50.44
- f_number: 1.43 to 2.26
- half_field_deg: 25.2 to 3.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 10 elements and 2 aspheric surfaces. The focal length is 6.7 to 50.44 mm at f/1.43
to 2.26, with a half field of 25.2 to 3.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.7 | 1.43 | 25.2 | 0.8 | 13.844 | 4.76 | 3.608 | 0.009994 |
| 2 | 18.383 | not given | not given | 11.933 | 6.422 | 2.51 | 5.858 | 0.009674 |
| 3 | 50.44 | 2.26 | 3.6 | 19.316 | 1.5 | 6.762 | 1.606 | 0.008547 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.9885 | 1.5 | 1.84666 / 23.78 | element 1 |
| 2 | 24.8892 | 4.5 | 1.60311 / 60.7 | element 2 |
| 3 | -377.4066 | 0.15 | air |  |
| 4 | 23.454 | 3.4 | 1.63854 / 55.38 | element 3 |
| 5 | 100.3216 | d5 | air |  |
| 6 | 104.0635 | 1.1 | 1.6968 / 55.52 | element 4 |
| 7 | 7.2555 | 2.6 | air |  |
| 8 | -9.8423 | 1 | 1.60311 / 60.7 | element 5 |
| 9 | 10.3952 | 2 | 1.84666 / 23.78 | element 6 |
| 10 | 95.3109 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 11.796 | 4 | 1.60311 / 60.7 | element 7, asphere |
| 13 | -33.4377 | 0.2 | air |  |
| 14 | 11.0871 | 2.65 | 1.56873 / 63.16 | element 8 |
| 15 | 33.0044 | 0.35 | air |  |
| 16 | 106.7443 | 0.9 | 1.84666 / 23.78 | element 9 |
| 17 | 10.3881 | d17 | air |  |
| 18 | 13.2932 | 3.1 | 1.56873 / 63.16 | element 10, asphere |
| 19 | -19.6489 | d19 | air |  |
| 20 | infinity | 1 | 1.51633 / 64.15 |  |
| 21 | infinity | 0.7 | air |  |
| 22 | infinity | 5.86 | 1.54771 / 62.83 |  |
| 23 | infinity | 1.21 | air |  |
| 24 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.043E-04 | -4.971E-07 | 2.0608E-09 |
| 18 | 0 | -2.0376E-04 | -2.2521E-06 | 2.915E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 12 in text.md |
| f_2 | focal length | position 2 | 18.383 | mm | 0.0735 | printed | lens table of Embodiment 12 in text.md |
| f_3 | focal length | position 3 | 50.44 | mm | 0.202 | printed | lens table of Embodiment 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
