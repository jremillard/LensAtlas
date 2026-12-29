# Zoom lens, 10 elements, 6.49 to 48.89 mm, f/1.5 to 2.1

- lens: US5189558A/embodiment-4
- source: US5189558A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.49 to 48.89
- f_number: 1.5 to 2.1
- half_field_deg: 25.9 to 3.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal system having short total
length". It has 10 elements and one aspheric surface. The focal length is 6.49 to 48.89 mm at f/1.5
to 2.1, with a half field of 25.9 to 3.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d17 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.49 | 1.5 | 25.9 | 1.3 | 16.688 | 4.934 | 3.66 | 0.009749 |
| 2 | 17.82 | not given | not given | 10.119 | 7.869 | 2.472 | 6.123 | 0.008778 |
| 3 | 48.89 | 2.1 | 3.7 | 16.488 | 1.5 | 6.157 | 2.437 | 0.00854 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.1461 | 1 | 1.80518 / 25.43 | element 1 |
| 2 | 25.5792 | 5.2 | 1.60311 / 60.7 | element 2 |
| 3 | -82.8557 | 0.15 | air |  |
| 4 | 18.9721 | 3.75 | 1.60311 / 60.7 | element 3 |
| 5 | 50.8855 | d5 | air |  |
| 6 | 293.8083 | 1.1026 | 1.6968 / 55.52 | element 4 |
| 7 | 7.3631 | 2 | air |  |
| 8 | -10.8606 | 1 | 1.6968 / 55.52 | element 5 |
| 9 | 9.0391 | 2.4 | 1.80518 / 25.43 | element 6 |
| 10 | -479.7696 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 11.14 | 4.2 | 1.6968 / 55.52 | element 7 |
| 13 | -43.831 | 0.3 | air |  |
| 14 | 8.2915 | 2.4 | 1.6968 / 55.52 | element 8 |
| 15 | 19.0091 | 0.6044 | air |  |
| 16 | -27.4999 | 1.2104 | 1.80518 / 25.43 | element 9 |
| 17 | 7.3325 | d17 | air |  |
| 18 | 9.6114 | 4.1 | 1.56384 / 60.69 | element 10, asphere |
| 19 | -15.3541 | d19 | air |  |
| 20 | infinity | 5.1 | 1.54771 / 62.83 |  |
| 21 | infinity | 1.21 | air |  |
| 22 | infinity | 0.6 | 1.48749 / 70.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 18 | 0 | -3.9357E-04 | -4.0862E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.49 | mm | 0.026 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 17.82 | mm | 0.0713 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 48.89 | mm | 0.196 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
