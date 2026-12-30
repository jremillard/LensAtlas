# Zoom lens, 5 elements, 3.3 to 9.9 mm, f/2.47 to 4

- lens: US6025961A/embodiment-16
- source: US6025961A
- example: Embodiment 16, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 9.9
- f_number: 2.47 to 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having two lens units". It has 5
elements and 5 aspheric surfaces. The focal length is 3.3 to 9.9 mm at f/2.47 to 4. The table gives
3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 |
|---|---|---|---|---|---|---|
| 1 | 3.3 | 2.47 | not given | 10.746 | 1.5 | 2.000773 |
| 2 | 5.7 | 3.02 | not given | 4.434 | 4.235 | 2.001519 |
| 3 | 9.9 | 4 | not given | 0.8 | 8.959 | 2.003041 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.678 | 1.5 | 1.7725 / 49.77 | element 1, asphere |
| 2 | 3.134 | 2 | air |  |
| 3 | 44.947 | 1 | 1.84666 / 23.82 | element 2, asphere |
| 4 | -29.207 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 3.927 | 5 | 1.58913 / 61.11 | element 3, asphere |
| 7 | -3.366 | 0.54 | 1.80741 / 31.59 | element 4 |
| 8 | -32.714 | 1.55 | air | asphere |
| 9 | -12.693 | 1 | 1.48749 / 70.44 | element 5 |
| 10 | -6.061 | d10 | air |  |
| 11 | infinity | 2.85 | 1.54426 / 69.6 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.451E-03 | -5.8597E-05 | 0 | 0 |
| 3 | 0 | -4.1168E-03 | 1.0342E-05 | 2.2397E-05 | 5.4609E-08 |
| 4 | 0 | -4.3766E-03 | 3.0539E-05 | 0 | 0 |
| 6 | 0 | -4.6556E-04 | 1.9107E-05 | -1.2057E-06 | 2.4604E-08 |
| 8 | 0 | 3.5849E-03 | 2.6291E-04 | -9.0595E-06 | 6.3499E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.051 | printed | lens table of Embodiment 16 in text.md |
| f_2 | focal length | position 2 | 5.7 | mm | 0.051 | printed | lens table of Embodiment 16 in text.md |
| f_3 | focal length | position 3 | 9.9 | mm | 0.051 | printed | lens table of Embodiment 16 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
