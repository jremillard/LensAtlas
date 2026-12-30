# Zoom lens, 11 elements, 5.17 to 15.89 mm, f/3.5 to 4.2

- lens: US7995284B2/embodiment-4
- source: US7995284B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.17 to 15.89
- f_number: 3.5 to 4.2
- half_field_deg: 38.7 to 13.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and image pickup apparatus". It has 11
elements and 9 aspheric surfaces. The focal length is 5.17 to 15.89 mm at f/3.5 to 4.2, with a half
field of 38.7 to 13.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d15 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.17 | 3.5 | 38.7 | 0.41 | 5.73 | 6.19 | 2.14 |
| 2 | 9.06 | 3.7 | 23.3 | 3.46 | 2.68 | 3.87 | 4.46 |
| 3 | 15.89 | 4.2 | 13.8 | 5.73 | 0.41 | 1.66 | 6.67 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32 | 0.8 | 1.9229 / 20.8 | element 1, asphere |
| 2 | 8.559 | 2.1 | air | asphere |
| 3 | infinity | 7 | 1.9037 / 31.3 |  |
| 4 | infinity | 0.25 | air |  |
| 5 | 9.775 | 2 | 1.6935 / 53.2 | element 2, asphere |
| 6 | -16.192 | d6 | air | asphere |
| 7 | -16.089 | 0.42 | 1.8513 / 40.1 | element 3 |
| 8 | 6.786 | 0.77 | air | asphere |
| 9 | -15.184 | 0.4 | 1.883 / 40.8 | element 4 |
| 10 | 9.1 | 0.85 | 1.9459 / 17.9 | element 5 |
| 11 | -131.37 | d11 | air |  |
| 12 | 10.43 | 1.32 | 1.6226 / 58.1 | element 6, asphere |
| 13 | -19.421 | 0.2 | air | asphere |
| 14 | infinity | 1.5 | air | stop |
| 15 | infinity | d15 | air |  |
| 16 | 13.985 | 2.3 | 1.6226 / 58.1 | element 7, asphere |
| 17 | -5.644 | 0.4 | 1.7618 / 26.6 | element 8 |
| 18 | -11.536 | d18 | air |  |
| 19 | -17.11 | 0.42 | 2.0006 / 25.45 | element 9 |
| 20 | 24.332 | 1.55 | air |  |
| 21 | 8.997 | 1.9 | 1.4875 / 70.4 | element 10 |
| 22 | -19.026 | 3.5 | air |  |
| 23 | -19.402 | 0.8 | 1.525 / 56.5 | element 11, asphere |
| 24 | -100 | 1.8 | air |  |
| 25 | infinity | 0.5 | 1.5567 / 58.5 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.4101E-04 | 1.3478E-05 | -1.2189E-07 | 0 |
| 2 | 0 | -5.6994E-04 | 1.441E-05 | -4.2377E-09 | 0 |
| 5 | 0 | -2.757E-04 | -1.5112E-07 | -3.8112E-08 | -1.1584E-09 |
| 6 | 0 | -1.4209E-05 | 1.8223E-06 | -1.2238E-07 | 1.1825E-09 |
| 8 | 0 | -5.3807E-04 | -5.6838E-06 | 6.7914E-08 | 0 |
| 12 | 0 | -3.0447E-04 | 9.641E-06 | -2.2452E-07 | 1.2719E-08 |
| 13 | 0 | -1.0354E-06 | 8.1909E-06 | -5.4551E-21 | 3.2401E-21 |
| 16 | 0 | -2.2458E-04 | 3.4613E-06 | -1.9374E-07 | 8.6023E-09 |
| 23 | 0 | -1.3449E-03 | 3.2639E-05 | -2.8825E-06 | 8.5555E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.17 | mm | 0.0207 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 9.06 | mm | 0.0362 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 15.89 | mm | 0.0636 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
