# Zoom lens, 8 elements, 4.82 to 13.8 mm, f/2.02 to 2

- lens: US7227700B2/example-5
- source: US7227700B2
- example: Example 5, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.82 to 13.8
- f_number: 2.02 to 2
- half_field_deg: 39.42 to 15.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide zoom lens system". It has 8 elements and 3
aspheric surfaces. The focal length is 4.82 to 13.8 mm at f/2.02 to 2, with a half field of 39.42 to
15.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 7.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 4.82 | 2.02 | 39.42 | 16.37216 | 5.18651 | 0.590137 |
| 2 | 8.2 | not given | not given | 7.57905 | 10.40532 | 0.590225 |
| 3 | 13.8 | 2 | 15.195 | 2.49065 | 19.05186 | 0.590434 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.1823 | 1.7 | 1.75039 / 45.45 | element 1 |
| 2 | 4.9852 | 4 | air | asphere |
| 3 | -12.7107 | 1.1 | 1.497 / 81.61 | element 2 |
| 4 | 22.0104 | 0.8 | air |  |
| 5 | 18.1723 | 2 | 1.85026 / 32.35 | element 3 |
| 6 | -81.0308 | d6 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 7.9332 | 2.8 | 1.58332 / 59.1 | element 4, asphere |
| 9 | -36.7576 | 0.5 | air | asphere |
| 10 | 11.2765 | 3.2 | 1.65844 / 50.88 | element 5 |
| 11 | -12.1518 | 1 | 1.85026 / 32.35 | element 6 |
| 12 | 5.5478 | 1 | air |  |
| 13 | 11.429 | 2 | 1.497 / 81.61 | element 7 |
| 14 | -18.6754 | d14 | air |  |
| 15 | 12 | 2.1 | 1.48749 / 70.24 | element 8 |
| 16 | -161.0078 | 1.1838 | air |  |
| 17 | infinity | 1.56 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.6736 | air |  |
| 19 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.4271 | -5.2411E-05 | -3.0846E-06 | 2.0365E-07 | -4.9556E-09 |
| 8 | -0.858 | -1.7675E-06 | 2.4805E-07 | -1.5847E-08 | -1.85E-09 |
| 9 | -1.8063 | 0 | 0 | -8.1833E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.82 | mm | 0.0193 | printed | lens table of Example 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.42 deg, position 1 | 3.75 | mm | 0.075 | printed | lens table of Example 5 in text.md |
| f_2 | focal length | position 2 | 8.2 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | lens table of Example 5 in text.md |
| f_3 | focal length | position 3 | 13.8 | mm | 0.0552 | printed | lens table of Example 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0069 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
