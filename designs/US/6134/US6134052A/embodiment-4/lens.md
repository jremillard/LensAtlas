# Eyepiece, 4 elements, 11.54 to 5.97 mm

- lens: US6134052A/embodiment-4
- source: US6134052A
- example: Embodiment 4, in text.md
- type: eyepiece
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 11.54 to 5.97
- f_number: not given
- half_field_deg: 22
- wavelength_um: 0.5876
- reading: program

## Description

An eyepiece by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Variable-power type
observational optical system and a variable-power type eyepiece lens system". It has 4 elements and
2 aspheric surfaces. The focal length is 11.54 to 5.97 mm, with a half field of 22 degrees. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 11 in front of surface 1, as printed in the patent.
- Entrance pupil diameter 3.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 11.54 | not given | 22 | 8.049 | 6.135 | -2.376033 |
| 2 | 7.94 | not given | not given | 4.967 | 12.647 | -5.879594 |
| 3 | 5.97 | not given | not given | 1.485 | 17.947 | -7.725603 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.666 | 1.5 | 1.80518 / 25.4 | element 1 |
| 2 | 7.153 | 4.7 | 1.6516 / 58.5 | element 2 |
| 3 | 74.15 | d3 | air |  |
| 4 | 10.544 | 5 | 1.49176 / 57.4 | element 3 |
| 5 | -10.812 | d5 | air | asphere |
| 6 | -39.796 | 1.35 | 1.49176 / 57.4 | element 4, asphere |
| 7 | 11.219 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | -1 | 7.647E-04 | -5.5E-06 | 0 |
| 6 | 0 | 1.636E-04 | 6.58E-06 | -2.714E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 11.54 | mm | 0.0462 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | -2.38 | mm | 0.00952 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 7.94 | mm | 0.0318 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | -5.88 | mm | 0.0235 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 5.97 | mm | 0.0239 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | -7.73 | mm | 0.0309 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: it is the eye point EP of the patent. The table runs from the eye to the object image. The
  pupil diameter of 3.0 mm and the half angle of view of 22.0 degrees are those at the eye.
