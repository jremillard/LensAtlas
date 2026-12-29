# Eyepiece, 4 elements, 11.45 to 5.85 mm

- lens: US6134052A/embodiment-2
- source: US6134052A
- example: Embodiment 2, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.45 to 5.85
- f_number: not given
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Variable-power type
observational optical system and a variable-power type eyepiece lens system". It has 4 elements and
2 aspheric surfaces. The focal length is 11.45 to 5.85 mm, with a half field of 22 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 13 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 3.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 11.45 | not given | 22 | 8.692 | 5.722 | -2.306104 |
| 2 | 7.64 | not given | not given | 5.192 | 11.745 | -4.904273 |
| 3 | 5.85 | not given | not given | 2.07 | 16.073 | -6.136799 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.381 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 8.936 | 4.7 | 1.6516 / 58.5 | element 2 |
| 3 | -34.378 | d3 | air |  |
| 4 | 13.869 | 4.4 | 1.49176 / 57.4 | element 3 |
| 5 | -13.869 | d5 | air | asphere |
| 6 | -29.911 | 1.35 | 1.49176 / 57.4 | element 4, asphere |
| 7 | 8.423 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | -1 | 4.554E-04 | -3.45E-06 | 0 | 0 |
| 6 | 0 | 4.071E-04 | 1.148E-05 | -1.81E-06 | 6.645E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.45 | mm | 0.0458 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | -2.31 | mm | 0.00924 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 7.64 | mm | 0.0306 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | -4.9 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 5.85 | mm | 0.0234 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | -6.14 | mm | 0.0246 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it is the eye point EP of the patent. The table runs from the eye to the object image. The
  pupil diameter of 3.0 mm and the half angle of view of 22.0 degrees are those at the eye.
- Back focus: the first fB is printed as 2.31 without its minus sign.
