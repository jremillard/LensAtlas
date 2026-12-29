# Zoom lens, 8 elements, 37.9 to 6.7 mm, f/1.94 to 2.06

- lens: US5543970A/embodiment-49
- source: US5543970A
- example: Embodiment 49, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 37.9 to 6.7
- f_number: 1.94 to 2.06
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Camera Kabushiki Kaisha from the patent "Zoom lens system". It has 8 elements
and 4 aspheric surfaces. The focal length is 37.9 to 6.7 mm at f/1.94 to 2.06. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 37.9 | 1.938 | not given | 17.104 | 1 | 3.5 | 1 | 1.456469 |
| 2 | 15 | 2.096 | not given | 9.656 | 8.447 | 1.863 | 2.637 | 1.459128 |
| 3 | 6.7 | 2.06 | not given | 1 | 17.104 | 2.072 | 2.428 | 1.457859 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.523 | 1.1 | 1.8335 / 21 | element 1 |
| 2 | 13.136 | 0.8 | air |  |
| 3 | 14.089 | 5.8 | 1.6968 / 56.47 | element 2 |
| 4 | 221.028 | d4 | air | asphere |
| 5 | -102.927 | 0.9 | 1.7725 / 49.77 | element 3 |
| 6 | 5.611 | 2.6 | air |  |
| 7 | 93.696 | 2.5 | 1.8335 / 21 | element 4 |
| 8 | -44.358 | d8 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 13.64 | 2.5 | 1.713 / 53.93 | element 5 |
| 11 | -62.699 | 2 | air | asphere |
| 12 | 78.902 | 0.9 | 1.84666 / 23.82 | element 6 |
| 13 | 9.098 | 3.6 | 1.7545 / 51.57 | element 7 |
| 14 | -8.982 | d14 | air | asphere |
| 15 | 100 | 0.9 | 1.7725 / 49.77 | element 8 |
| 16 | 8.771 | 2 | air |  |
| 17 | infinity | 5.5 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 4.9057E-06 | 1.1251E-08 | -8.7377E-10 | 7.4229E-12 | -3.0645E-14 |
| 8 | 0 | -3.2563E-04 | -1.9605E-06 | -4.145E-08 | -6.3958E-09 | -4.2775E-11 |
| 11 | 0 | 3.9421E-04 | 1.2645E-06 | -2.066E-07 | 3.3031E-08 | -1.0466E-09 |
| 14 | 0 | 2.8947E-04 | -9.4543E-07 | 3.9259E-07 | -5.902E-08 | 1.9613E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 37.9 | mm | 0.152 | printed | lens table of Embodiment 49 in text.md |
| f_2 | focal length | position 2 | 15 | mm | 0.06 | printed | lens table of Embodiment 49 in text.md |
| f_3 | focal length | position 3 | 6.7 | mm | 0.051 | printed | lens table of Embodiment 49 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
