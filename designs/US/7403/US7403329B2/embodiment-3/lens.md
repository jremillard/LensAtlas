# Zoom lens, 7 elements, 4.536 to 12.887 mm, f/2.68 to 4.51

- lens: US7403329B2/embodiment-3
- source: US7403329B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.536 to 12.887
- f_number: 2.68 to 4.51
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Electronic imaging apparatus". It has 7 elements
and 3 aspheric surfaces. The focal length is 4.536 to 12.887 mm at f/2.68 to 4.51. The table gives 3
positions.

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

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.53596 | 2.6768 | not given | 13.46349 | 1.72541 | 1.2 | 2.369252 |
| 2 | 8.69926 | 3.7425 | not given | 5.72601 | 0.6 | 6.55121 | 2.349058 |
| 3 | 12.8869 | 4.5083 | not given | 1.5 | 1.78838 | 7.63629 | 2.368137 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.5785 | 0.8 | 1.7432 / 49.34 | element 1 |
| 2 | 5.202 | 1.7628 | air | asphere |
| 3 | 7.409 | 1.8 | 1.80518 / 25.42 | element 2 |
| 4 | 12.1145 | d4 | air |  |
| 5 | infinity | -0.2 | air | stop |
| 6 | 3.8043 | 2 | 1.8061 / 40.92 | element 3, asphere |
| 7 | 14.5 | 0.6 | 1.84666 / 23.78 | element 4 |
| 8 | 3.354 | 0.35 | air |  |
| 9 | 12.641 | 1.3 | 1.7725 / 49.6 | element 5 |
| 10 | -8.3014 | 0.8126 | air |  |
| 11 | infinity | d11 | air |  |
| 12 | -31.5077 | 0.6 | 1.801 / 34.97 | element 6 |
| 13 | 24.0651 | d13 | air |  |
| 14 | infinity | 0.6 | 1.7432 / 49.34 |  |
| 15 | infinity | 1.6 | 1.7432 / 49.34 | element 7 |
| 16 | -8.8748 | d16 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A11 | A13 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -4.1214E-04 | 5.9789E-06 | -1.4243E-06 | 0 | 0 | 0 | 0 |
| 6 | 0 | -1.1522E-03 | -5.464E-05 | -1.6607E-06 | 0 | 0 | 0 | 0 |
| 16 | 0 | 7.3474E-04 | 1.3929E-05 | -2.0651E-06 | 1.72541E+00 | 1.2E+00 | 7E-01 | 1.20758E+00 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.53596 | mm | 0.0181 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 8.69926 | mm | 0.0348 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 12.8869 | mm | 0.0515 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
