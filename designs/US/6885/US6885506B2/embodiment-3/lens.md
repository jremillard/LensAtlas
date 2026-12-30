# Wide-angle zoom lens for reflex cameras, 18.6-53.3 mm, f/3.4-5.8, embodiment 3

- lens: US6885506B2/embodiment-3
- source: US6885506B2
- example: Embodiment 3, table 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 18.6 to 53.341
- f_number: 3.4 to 5.8
- half_field_deg: 50.8 to 21.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by PENTAX Corporation from the patent "Wide-angle zoom lens system". It has 15 elements
and 4 aspheric surfaces. The focal length is 18.6 to 53.341 mm at f/3.4 to 5.8, with a half field of
50.8 to 21.8 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d12 | d17 | d20 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 18.6 | 3.4 | 50.8 | 31.71 | 18.69 | 1.79 | 15.4 | 37 |
| 2 | 23.98 | 3.8 | 42.4 | 19.36 | 14.75 | 4.12 | 13.06 | 43.38 |
| 3 | 35 | 4.5 | 31.5 | 8.66 | 7.38 | 8.38 | 8.81 | 55.01 |
| 4 | 53.341 | 5.8 | 21.8 | 1.4 | 3.1 | 14.68 | 2.3 | 73.04667 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240.793 | 1.6 | 1.6968 / 55.5 | element 1 |
| 2 | 23.713 | 0.2 | 1.527 / 43.7 | element 2 |
| 3 | 18.002 | 9.06 | air | asphere |
| 4 | 102.026 | 1.6 | 1.6968 / 55.5 | element 3 |
| 5 | 30.476 | 0.1 | air |  |
| 6 | 20.304 | 2.2 | 1.52538 / 56.3 | element 4, asphere |
| 7 | 20.376 | 5.86 | air | asphere |
| 8 | 55.499 | 3.62 | 1.84666 / 23.8 | element 5 |
| 9 | 146.313 | d9 | air |  |
| 10 | 44.245 | 4.24 | 1.60342 / 38 | element 6 |
| 11 | -39.732 | 1.6 | 1.8061 / 40.9 | element 7 |
| 12 | 7212.805 | d12 | air | stop |
| 13 | 90.075 | 3.19 | 1.51742 / 52.4 | element 8 |
| 14 | -39.962 | 0.1 | air |  |
| 15 | 31.139 | 4.46 | 1.51742 / 52.4 | element 9 |
| 16 | -36.601 | 1.3 | 1.84666 / 23.8 | element 10 |
| 17 | 222.957 | d17 | air |  |
| 18 | -375.317 | 2.99 | 1.69895 / 30.1 | element 11 |
| 19 | -23.206 | 1.3 | 1.79952 / 42.2 | element 12 |
| 20 | 89.088 | d20 | air |  |
| 21 | 119.292 | 4.48 | 1.52538 / 56.3 | element 13, asphere |
| 22 | -25.697 | 0.1 | air |  |
| 23 | -5632.116 | 1.5 | 1.834 / 37.2 | element 14 |
| 24 | 24.364 | 5.32 | 1.51742 / 52.4 | element 15 |
| 25 | -265.456 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | -1 | 2.9563E-06 | -1.7807E-08 | 1.3876E-11 |
| 6 | -1 | -2.3265E-06 | -2.8621E-08 | 1.1896E-10 |
| 7 | -1 | -8.6218E-06 | -1.7031E-08 | 1.0722E-10 |
| 21 | -1 | -1.8068E-05 | -1.1262E-08 | 6.7757E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 18.6 | mm | 0.0744 | printed | Embodiment 3, table 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 37 | mm | 0.3 | printed | Embodiment 3, table 3 in text.md |
| f_2 | focal length | position 2 | 23.98 | mm | 0.0959 | printed | Embodiment 3, table 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 43.38 | mm | 0.3 | printed | Embodiment 3, table 3 in text.md |
| f_3 | focal length | position 3 | 35 | mm | 0.14 | printed | Embodiment 3, table 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 55.01 | mm | 0.3 | printed | Embodiment 3, table 3 in text.md |
| f_4 | focal length | position 4 | 53.341 | mm | 0.213 | printed | Embodiment 3, table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- At position 4 the image lies 73.05 mm behind the last surface; the printed 72.79 mm belongs to
  slightly other spaces.
- The stop is 1.70 mm in front of surface 13 and moves with it.
- Lost minus sign: `A6` of surface 21 is printed as 0.11262e-7. With the minus sign, as in
  embodiment 2, the spot of light is 5 to 15 times smaller over most of the field at all four
  positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
