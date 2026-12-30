# Zoom lens, 9 elements, 5.63 to 16.8 mm, f/2.08 to 5

- lens: US7248418B2/example-4
- source: US7248418B2
- example: Example 4, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.63 to 16.8
- f_number: 2.08 to 5
- half_field_deg: 28.05 to 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 9 elements and 4 aspheric surfaces. The focal length is 5.63 to 16.8 mm
at f/2.08 to 5, with a half field of 28.05 to 10.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d15 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.63 | 2.08 | 28.05 | 0.95 | 10.69 | 2.77 | 0.7 | 0.59746 |
| 2 | 11.07 | not given | not given | 2.52 | 4.61 | 0.98 | 6.99 | 0.616784 |
| 3 | 16.8 | 5 | 10.1 | 1.84 | 0.8 | 0.51 | 11.96 | 0.635626 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.153 | 0.8 | 1.603112 / 60.6 | element 1 |
| 2 | 11.083 | 2.3 | air |  |
| 3 | infinity | 10 | 1.772499 / 49.6 |  |
| 4 | infinity | d4 | air |  |
| 5 | 199.961 | 0.7 | 1.772499 / 49.6 | element 2 |
| 6 | 22.845 | 1.4 | 1.805181 / 25.4 | element 3 |
| 7 | 242.865 | d7 | air |  |
| 8 | infinity | 0.7 | air | stop |
| 9 | 5.245 | 2 | 1.48749 / 70.2 | element 4 |
| 10 | -35.017 | 0.25 | air |  |
| 11 | -12.568 | 1.7 | 1.719995 / 50.2 | element 5 |
| 12 | -3.94 | 0.6 | 1.834 / 37.2 | element 6 |
| 13 | -109.961 | 0.5 | air |  |
| 14 | 18.634 | 2 | 1.583126 / 59.4 | element 7, asphere |
| 15 | -5.135 | d15 | air | asphere |
| 16 | 151.895 | 1.2 | 1.749497 / 35.3 | element 8, asphere |
| 17 | 121.189 | 1 | air | asphere |
| 18 | -3.555 | 0.7 | 1.729157 / 54.7 | element 9 |
| 19 | -20.295 | d19 | air |  |
| 20 | infinity | 0.6 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | 16.6335 | -3.21818E-03 | -1.86168E-04 | 5.40611E-06 | -2.02531E-06 |
| 15 | 0.253718 | 3.69525E-04 | -1.49964E-04 | 1.1837E-05 | -1.34525E-06 |
| 16 | -5257200 | 5.24497E-03 | -1.79913E-04 | 7.42054E-05 | -3.9418E-06 |
| 17 | -3877820 | 4.24203E-03 | 4.38752E-05 | 2.06324E-05 | 5.70011E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.63 | mm | 0.0225 | printed | lens table of Example 4 in text.md |
| f_2 | focal length | position 2 | 11.07 | mm | 0.0443 | printed | lens table of Example 4 in text.md |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
