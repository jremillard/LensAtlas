# Zoom lens, 5 elements, 3.3 to 9.9 mm, f/2.42 to 4

- lens: US6025961A/embodiment-17
- source: US6025961A
- example: Embodiment 17, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.3 to 9.9
- f_number: 2.42 to 4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system having two lens units". It has 5
elements and 5 aspheric surfaces. The focal length is 3.3 to 9.9 mm at f/2.42 to 4. The table gives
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
| 1 | 3.3 | 2.42 | not given | 10.262 | 1.5 | 2.82842 |
| 2 | 5.7 | 2.99 | not given | 4.257 | 4.102 | 2.827698 |
| 3 | 9.9 | 4 | not given | 0.8 | 8.597 | 2.824245 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.744 | 1.5 | 1.7725 / 49.77 | element 1, asphere |
| 2 | 3.062 | 2 | air |  |
| 3 | 194.671 | 1 | 1.84666 / 23.82 | element 2, asphere |
| 4 | -20.325 | d4 | air | asphere |
| 5 | infinity | 0.2 | air | stop |
| 6 | 4.219 | 5 | 1.58913 / 61.11 | element 3, asphere |
| 7 | -3.288 | 0.5 | 1.80741 / 31.59 | element 4 |
| 8 | -18.626 | 0.56 | air |  |
| 9 | 19.998 | 1 | 1.48749 / 70.44 | element 5 |
| 10 | -43.337 | d10 | air | asphere |
| 11 | infinity | 2.85 | 1.54426 / 69.6 |  |
| 12 | infinity | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.3393E-03 | -5.605E-05 | 0 | 0 |
| 3 | 0 | -4.1114E-03 | 3.5997E-06 | 2.2144E-05 | 1.6562E-07 |
| 4 | 0 | -4.372E-03 | 7.1031E-06 | 0 | 0 |
| 6 | 0 | -5.9316E-04 | -2.0585E-05 | 6.8505E-06 | -4.7182E-07 |
| 10 | 0 | 3.6683E-03 | 2.1833E-04 | -6.2222E-06 | 4.8613E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.3 | mm | 0.051 | printed | lens table of Embodiment 17 in text.md |
| f_2 | focal length | position 2 | 5.7 | mm | 0.051 | printed | lens table of Embodiment 17 in text.md |
| f_3 | focal length | position 3 | 9.9 | mm | 0.051 | printed | lens table of Embodiment 17 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
