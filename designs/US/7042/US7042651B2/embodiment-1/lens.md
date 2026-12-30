# Zoom lens, 7 elements, 3.33 to 9.25 mm, f/2.8 to 4.9

- lens: US7042651B2/embodiment-1
- source: US7042651B2
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33 to 9.25
- f_number: 2.8 to 4.9
- half_field_deg: 35.24 to 11.745
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Vari-focal optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 3.33 to 9.25 mm at f/2.8 to 4.9, with a half field of
35.24 to 11.745 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 3.33 | 2.8 | 35.24 | 6.03 | 0.8 | 1.46 | 0.4950963 |
| 2 | 5.55 | 3.72 | 19.935 | 3.17 | 1.62 | 3.5 | 0.4883359 |
| 3 | 9.25 | 4.9 | 11.745 | 0.8 | 3.87 | 3.62 | 0.4909642 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.02 | 0.5 | 1.6204 / 60.3 | element 1, asphere |
| 2 | 3.5 | 0.72 | air |  |
| 3 | 6.52 | 0.9 | 1.7552 / 27.5 | element 2 |
| 4 | 47.5 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.24 | 1.33 | 1.5638 / 60.7 | element 3, asphere |
| 7 | -10.45 | 0.1 | air |  |
| 8 | 5.04 | 0.97 | 1.6204 / 60.3 | element 4 |
| 9 | -6.14 | 0.5 | 1.74 / 28.3 | element 5 |
| 10 | 4.51 | d10 | air | asphere |
| 11 | -8.12 | 0.5 | 1.4875 / 70.2 | element 6 |
| 12 | 5.29 | d12 | air | asphere |
| 13 | 7.26 | 1.45 | 1.6204 / 60.3 | element 7 |
| 14 | -6.05 | 0.1 | air | asphere |
| 15 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.1458E-03 | -2.3179E-04 | 9.7435E-06 |
| 4 | 0 | 2.7101E-05 | -1.0163E-04 | -5.6436E-06 |
| 6 | 0 | -1.0502E-03 | -1.4347E-04 | -2.0548E-05 |
| 10 | 0 | 1.0709E-02 | 1.1991E-03 | 5.3274E-04 |
| 12 | 0 | 2.0691E-03 | -1.0907E-03 | 1.0683E-04 |
| 14 | 0 | 2.4658E-03 | -1.4889E-05 | -1.5349E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.006 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 5.55 | mm | 0.006 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 9.25 | mm | 0.006 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
