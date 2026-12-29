# Zoom lens, 5 elements, 22.7 to 63.7 mm, f/5.9 to 11.5

- lens: US6185049B1/embodiment-8
- source: US6185049B1
- example: Embodiment 8, in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 63.7
- f_number: 5.9 to 11.5
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 5 elements and 4
aspheric surfaces. The focal length is 22.7 to 63.7 mm at f/5.9 to 11.5. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 22.7 | 5.9 | not given | 2.116 | 7.799 | 6.999927 |
| 2 | 42.6 | 9 | not given | 6.392 | 3.522 | 22.365983 |
| 3 | 63.7 | 11.5 | not given | 8.235 | 1.68 | 38.383092 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -38 | 1 | 1.84666 / 23.83 | element 1 |
| 2 | -90.372 | 0.1 | air |  |
| 3 | 9.689 | 2.067 | 1.48749 / 70.44 | element 2 |
| 4 | 30.829 | d4 | air |  |
| 5 | infinity | 1.3 | air | stop |
| 6 | 43.478 | 1.05 | 1.522 / 52.2 | element 3, asphere |
| 7 | 43.142 | 1.3 | air | asphere |
| 8 | -9.8 | 2.3 | 1.6779 / 55.52 | element 4 |
| 9 | -5.806 | d9 | air |  |
| 10 | -9.683 | 1.1 | 1.522 / 53 | element 5, asphere |
| 11 | 29.476 | d11 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -1.2978342E-04 | -4.147128E-04 | 7.7000656E-05 | -1.051608E-05 | 5.9325135E-07 | 0 | 0 |
| 7 | 0 | 1.4572946E-03 | -5.0315764E-04 | 9.5901632E-05 | -1.1355048E-05 | 5.4115815E-07 | 0 | 0 |
| 10 | -13.8046 | -1.9371648E-03 | 6.5751863E-05 | -2.0152916E-06 | 4.8889278E-08 | -8.0470695E-10 | 6.9053297E-12 | -1.6614854E-14 |
| 11 | 0 | -4.4267709E-04 | 4.56602E-06 | 1.0205225E-07 | -4.5404241E-09 | 6.9791627E-11 | -5.1020971E-13 | 1.4845885E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | lens table of Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 42.6 | mm | 0.17 | printed | lens table of Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 63.7 | mm | 0.255 | printed | lens table of Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 6.370 for the third focal length, with the decimal point in the wrong place.
