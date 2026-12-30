# Zoom lens, 7 elements, 3.33 to 9.23 mm, f/2.8 to 4.82

- lens: US7042651B2/embodiment-4
- source: US7042651B2
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.33 to 9.23
- f_number: 2.8 to 4.82
- half_field_deg: 34.68 to 11.56
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Vari-focal optical system". It has 7 elements
and 6 aspheric surfaces. The focal length is 3.33 to 9.23 mm at f/2.8 to 4.82, with a half field of
34.68 to 11.56 degrees. The table gives 3 positions.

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
| 1 | 3.33 | 2.8 | 34.68 | 5.03 | 0.56 | 1.3 | 0.4813152 |
| 2 | 5.55 | 3.57 | 19.43 | 2.23 | 1.79 | 1.87 | 0.4776332 |
| 3 | 9.23 | 4.82 | 11.56 | 0.52 | 3.74 | 2.63 | 0.4506985 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.98 | 0.5 | 1.6204 / 60.3 | element 1, asphere |
| 2 | 3.25 | 0.29 | air |  |
| 3 | 4.29 | 0.94 | 1.7552 / 27.5 | element 2 |
| 4 | 13.18 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 3.3 | 1.01 | 1.6204 / 60.3 | element 3, asphere |
| 7 | -12.57 | 0.1 | air |  |
| 8 | 4.49 | 0.99 | 1.6204 / 60.3 | element 4 |
| 9 | -5.35 | 0.5 | 1.74 / 28.3 | element 5 |
| 10 | 4.84 | d10 | air | asphere |
| 11 | -11.06 | 0.5 | 1.5174 / 52.4 | element 6 |
| 12 | 3.62 | d12 | air | asphere |
| 13 | 9.4 | 1.54 | 1.6779 / 50.7 | element 7 |
| 14 | -4.42 | 0.1 | air | asphere |
| 15 | infinity | 1.44 | 1.5477 / 62.8 | plate |
| 16 | infinity | 0.8 | air |  |
| 17 | infinity | 0.6 | 1.5163 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 4.0091E-03 | -2.7928E-04 | 1.4177E-05 |
| 4 | 0 | 3.4011E-04 | -1.851E-04 | -1.2851E-05 |
| 6 | 0 | -5.9142E-04 | -7.0142E-05 | -2.5056E-05 |
| 10 | 0 | 1.2471E-02 | 1.3152E-03 | 6.8878E-04 |
| 12 | 0 | 3.1795E-03 | -1.5075E-03 | 6.1765E-05 |
| 14 | 0 | 3.1479E-03 | -5.7541E-05 | 8.3945E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.33 | mm | 0.006 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 5.55 | mm | 0.006 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 9.23 | mm | 0.006 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
