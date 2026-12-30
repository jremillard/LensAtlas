# Zoom lens, 8 elements, 4.82 to 13.8 mm, f/2.68 to 2

- lens: US7227700B2/example-4
- source: US7227700B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.82 to 13.8
- f_number: 2.68 to 2
- half_field_deg: 39.27 to 15.21
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Wide zoom lens system". It has 8 elements and 2
aspheric surfaces. The focal length is 4.82 to 13.8 mm at f/2.68 to 2, with a half field of 39.27 to
15.21 degrees. The table gives 3 positions.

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
| 1 | 4.82 | 2.68 | 39.27 | 16.38732 | 6.53918 | 0.590001 |
| 2 | 8.2 | not given | not given | 7.59421 | 11.75799 | 0.590008 |
| 3 | 13.8 | 2 | 15.21 | 2.50581 | 20.40453 | 0.590022 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.4589 | 1.7 | 1.75039 / 45.45 | element 1 |
| 2 | 6.1061 | 3.6 | air | asphere |
| 3 | -29.9473 | 1.1 | 1.497 / 81.61 | element 2 |
| 4 | 8.159 | 1.3445 | air |  |
| 5 | 11.6574 | 2 | 1.85026 / 32.35 | element 3 |
| 6 | 95.5803 | d6 | air |  |
| 7 | infinity | 0.4 | air | stop |
| 8 | 7.4179 | 2.1 | 1.58332 / 59.1 | element 4, asphere |
| 9 | -47.5145 | 0.5 | air |  |
| 10 | 9.5928 | 2.5 | 1.65844 / 50.88 | element 5 |
| 11 | -11.8535 | 0.8 | 1.85026 / 32.35 | element 6 |
| 12 | 5.488 | 0.8 | air |  |
| 13 | 24.536 | 1.7 | 1.497 / 81.61 | element 7 |
| 14 | -12.143 | d14 | air |  |
| 15 | 12 | 2.1 | 1.48749 / 70.24 | element 8 |
| 16 | -161.0078 | 1.1838 | air |  |
| 17 | infinity | 1.52 | 1.5168 / 64.2 |  |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.794 | 5.0072E-05 | 4.0505E-07 | -1.6178E-08 | -8.3498E-10 |
| 8 | -0.5529 | -5.9206E-05 | -1.0147E-06 | 1.2711E-07 | -4.3646E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.82 | mm | 0.0193 | printed | lens table of Example 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.59 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 39.27 deg, position 1 | 3.75 | mm | 0.075 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 8.2 | mm | 0.051 | printed | lens table of Example 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.59 | mm | 0.006 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 13.8 | mm | 0.0552 | printed | lens table of Example 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.59 | mm | 0.0069 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
