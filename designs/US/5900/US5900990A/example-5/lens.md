# Zoom lens, 4 elements, 39.12 to 112.7 mm, f/4.6 to 9.4

- lens: US5900990A/example-5
- source: US5900990A
- example: Table 5 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.12 to 112.7
- f_number: 4.6 to 9.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of only four single lenses for compact cameras by Minolta, from the patent "Zoom lens
system". It has a positive front group and a negative rear group, which come closer to each other
for the long focal lengths.. One lens is made of plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the table. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 |
|---|---|---|---|---|
| 1 | 39.12 | 4.6 | 17.481 | 7.931703 |
| 2 | 66.4 | 6.6 | 9.171 | 32.30377 |
| 3 | 112.7 | 9.4 | 4.275 | 73.68142 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.47 | 2.5 | 1.84506 / 23.66 | element 1, asphere |
| 2 | 19.213 | 4.4 | air | asphere |
| 3 | 66.597 | 4.9 | 1.51823 / 58.96 | element 2 |
| 4 | -13.72 | d4 | air |  |
| 5 | -38.251 | 3.3 | 1.5251 / 56.38 | element 3, asphere |
| 6 | -23.278 | 4.88 | air | asphere |
| 7 | -10.531 | 1 | 1.6968 / 56.47 | element 4 |
| 8 | -39.448 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -1.6317927E-04 | 0 | -6.5704021E-07 | 0 | 4.3111817E-09 | 0 | 4.7029825E-11 | 0 | -1.8644185E-12 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | -1.2743823E-04 | 0 | -5.9661075E-07 | 0 | 2.4140226E-08 | 0 | -1.8884792E-10 | 0 | -1.0142869E-12 | 0 | 3.0974242E-15 | 0 | 1.4984081E-17 |
| 5 | 0 | -2.5655234E-04 | 2.000244E-04 | -4.0528325E-05 | 4.7570355E-06 | 8.7401961E-08 | -4.6474424E-08 | -7.1582188E-10 | 3.2183045E-10 | 8.2192802E-12 | -1.6161553E-12 | 3.3841061E-16 | 5.936587E-16 | 9.7281019E-17 | 1.16619E-17 |
| 6 | 0 | -2.4627092E-04 | 9.2983603E-05 | -1.420563E-05 | -2.7903202E-07 | 4.360849E-08 | 5.405482E-08 | -8.1915406E-09 | -3.1066538E-12 | 3.5971098E-11 | -8.5324018E-14 | -7.8903396E-14 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.12 | mm | 0.156 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 66.4 | mm | 0.266 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 112.7 | mm | 0.451 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to the 16th power and some of them are odd: z has terms in r^3, r^5 and
  so on.
- The table was read by an AI from the text of the patent and traced before it was taken.
