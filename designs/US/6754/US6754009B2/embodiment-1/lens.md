# Zoom lens, 12 elements, 2.88 to 62.61 mm, f/1.65 to 3.65

- lens: US6754009B2/embodiment-1
- source: US6754009B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.88 to 62.61
- f_number: 1.65 to 3.65
- half_field_deg: 26.7 to 1.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image taking apparatus having
the same". It has 12 elements and 2 aspheric surfaces. The focal length is 2.88 to 62.61 mm at
f/1.65 to 3.65, with a half field of 26.7 to 1.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d18 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 2.88 | 1.65 | 26.7 | 0.6 | 17.62 | 8.45 | 2 | 2.919828 |
| 2 | 13.44 | not given | not given | 11.43 | 6.8 | 4.59 | 5.86 | 2.921859 |
| 3 | 62.61 | 3.65 | 1.3 | 16.15 | 2.07 | 9.6 | 0.86 | 2.931439 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.796 | 0.99 | 1.84666 / 23.9 | element 1 |
| 2 | 17.769 | 3.5 | 1.603112 / 60.6 | element 2 |
| 3 | -260.959 | 0.15 | air |  |
| 4 | 16.478 | 2.4 | 1.696797 / 55.5 | element 3 |
| 5 | 44.399 | d5 | air |  |
| 6 | 49.401 | 0.65 | 1.834 / 37.2 | element 4 |
| 7 | 3.727 | 1.81 | air |  |
| 8 | -12.141 | 0.55 | 1.834807 / 42.7 | element 5 |
| 9 | 34.28 | 0.64 | air |  |
| 10 | 7.976 | 2.4 | 1.84666 / 23.9 | element 6 |
| 11 | -7.976 | 0 | 1.84666 / 23.9 | element 7 |
| 12 | -7.976 | 0.55 | 1.834 / 37.2 | element 8 |
| 13 | 13.863 | d13 | air |  |
| 14 | infinity | 0.8 | air | stop |
| 15 | 7.058 | 3.7 | 1.583126 / 59.4 | element 9, asphere |
| 16 | -22.554 | 0.13 | air | asphere |
| 17 | 9.361 | 0.6 | 1.84666 / 23.9 | element 10 |
| 18 | 5.71 | d18 | air |  |
| 19 | 9.121 | 2.8 | 1.51633 / 64.1 | element 11 |
| 20 | -5.874 | 0.55 | 1.805181 / 25.4 | element 12 |
| 21 | -10.712 | d21 | air |  |
| 22 | infinity | 3.32 | 1.51633 / 64.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 15 | -3.64446 | 1.06907E-03 | -2.54832E-05 | -4.4376E-07 | 8.28666E-08 | -2.48418E-09 |
| 16 | -12.4914 | 3.00127E-04 | -2.90161E-05 | 1.24208E-06 | 3.45311E-10 | -1.429E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.88 | mm | 0.0115 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 13.44 | mm | 0.0538 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 62.61 | mm | 0.25 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
