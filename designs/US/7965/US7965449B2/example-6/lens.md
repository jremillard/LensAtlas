# Projection lens, 14 elements, 9.69 mm, f/2

- lens: US7965449B2/example-6
- source: US7965449B2
- example: Table 6 in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 9.69
- f_number: 2
- half_field_deg: 50.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection lens by Fujinon for a projector. The rows run from the screen side to the display. It
has 14 elements and 4 aspheric surfaces. The focal length is 9.69 mm at f/2, with a half field of
50.7 degrees. The last block of glass stands for the prism and the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d26 |
|---|---|---|---|---|---|---|---|
| 1 | 9.69 | infinity | 2 | 50.7 | 18.46 | 20.04 | 0.009374932 |
| 2 | 9.69 | 1200 | 2 | 50.7 | 17.11 | 21.39 | 0.006138168 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -71.429 | 7 | 1.491 / 57.6 | element 1, asphere |
| 2 | -356.878 | 10 | air | asphere |
| 3 | 37.385 | 2.2 | 1.5168 / 64.2 | element 2 |
| 4 | 23.18 | 7.21 | air |  |
| 5 | 127.183 | 1.8 | 1.84666 / 23.8 | element 3 |
| 6 | 17.152 | d6 | air |  |
| 7 | -25.229 | 1.5 | 1.60311 / 60.7 | element 4 |
| 8 | 30.603 | 6 | 1.62004 / 36.3 | element 5 |
| 9 | -35.987 | d9 | air |  |
| 10 | 42.395 | 3.2 | 1.84666 / 23.8 | element 6 |
| 11 | -357.682 | -1 | air |  |
| 12 | infinity | 8.8 | air | stop |
| 13 | 27.61 | 1.2 | 1.804 / 46.6 | element 7 |
| 14 | 17.241 | 8.78 | 1.48749 / 70.4 | element 8 |
| 15 | -23.691 | 1.5 | 1.83481 / 42.7 | element 9 |
| 16 | 24.412 | 7.89 | 1.5168 / 64.2 | element 10 |
| 17 | -28.187 | 1.93 | air |  |
| 18 | 2980.825 | 3.2 | 1.51007 / 56.2 | element 11, asphere |
| 19 | -199.987 | 2.32 | air | asphere |
| 20 | -160.139 | 1.5 | 1.84666 / 23.8 | element 12 |
| 21 | 30.484 | 7.49 | 1.497 / 81.6 | element 13 |
| 22 | -55.247 | 0.4 | air |  |
| 23 | 51.991 | 8.66 | 1.497 / 81.6 | element 14 |
| 24 | -33.408 | 12.2 | air |  |
| 25 | infinity | 26.3 | 1.51633 / 64.1 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.2 | 1.6833179E-04 | 1.9321348E-05 | -6.1197444E-07 | 3.2983337E-09 | 1.1479153E-10 | -3.5426417E-13 | -1.9446689E-14 | -1.639494E-16 | -3.9411057E-19 | 7.9878294E-20 | 0 | 0 | 0 | 0 |
| 2 | -4.7978309 | 2.0990905E-04 | 9.7605422E-06 | -1.0989508E-07 | -4.7913099E-09 | -6.0890271E-11 | 4.5385919E-13 | 3.8913996E-14 | 6.1967508E-16 | 8.1821722E-18 | -4.7390034E-19 | 0 | 0 | 0 | 0 |
| 18 | -1 | 0 | 2.3764948E-05 | -4.5455659E-06 | 1.2609611E-07 | 4.2224246E-08 | -3.047946E-09 | -2.8454361E-11 | 6.2039243E-12 | 1.2063677E-14 | 1.1616194E-15 | 4.0378809E-17 | -8.3751689E-18 | 5.1619742E-19 | -9.9490178E-20 |
| 19 | -1 | 0 | 3.3090058E-05 | -4.6900465E-06 | 2.8755154E-07 | 4.2469918E-09 | 7.5823045E-10 | -2.2535191E-10 | 1.0334968E-11 | 1.6398611E-14 | 1.3204175E-15 | 4.9117093E-17 | -4.3161718E-18 | -1.0212228E-18 | -2.6426786E-20 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.69 | mm | 0.0388 | printed | Table 6 in text.md |
| f_2 | focal length | position 2 | 9.69 | mm | 0.0388 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Two focus settings: an object at infinity and at 1.2 m. The spaces d6 and d9 change.
- The table was read by an AI from the text of the patent and traced before it was taken.
