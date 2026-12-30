# Zoom lens, 4 elements, 39.12 to 112.7 mm, f/4.6 to 9.4

- lens: US5900990A/example-4
- source: US5900990A
- example: Table 4 in text.md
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
| 1 | 39.12 | 4.6 | 17.394 | 7.871647 |
| 2 | 55 | 5.5 | 11.592 | 21.96965 |
| 3 | 112.7 | 9.4 | 4.275 | 73.21018 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.588 | 2.5 | 1.92248 / 20.88 | element 1, asphere |
| 2 | 19.267 | 4.4 | air | asphere |
| 3 | 62.389 | 4.9 | 1.51763 / 53.47 | element 2 |
| 4 | -13.818 | d4 | air |  |
| 5 | -38.469 | 3.3 | 1.5251 / 56.38 | element 3, asphere |
| 6 | -23.353 | 4.88 | air | asphere |
| 7 | -10.527 | 1 | 1.713 / 53.93 | element 4 |
| 8 | -37.697 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -1.581996E-04 | 0 | -6.2891468E-07 | 0 | 4.5081049E-09 | 0 | 4.8280037E-11 | 0 | -1.8573952E-12 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | -1.296803E-04 | 0 | -6.0624689E-07 | 0 | 2.4034124E-08 | 0 | -1.8970549E-10 | 0 | -1.0194745E-12 | 0 | 3.0711966E-15 | 0 | 1.4867138E-17 |
| 5 | 0 | -2.5108199E-04 | 1.9994239E-04 | -4.0573203E-05 | 4.7522067E-06 | 8.7073871E-08 | -4.6485825E-08 | -7.1508157E-10 | 3.2203717E-10 | 8.247953E-12 | -1.6128747E-12 | 3.3841061E-16 | 5.936587E-16 | 9.7281019E-17 | 1.16619E-17 |
| 6 | 0 | -2.4549862E-04 | 9.2761299E-05 | -1.4237671E-05 | -2.8057472E-07 | 4.3586084E-08 | 5.4211192E-08 | -8.1915879E-09 | -5.416261E-12 | 3.5699098E-11 | -9.0115909E-14 | -7.485686E-14 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.12 | mm | 0.156 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 112.7 | mm | 0.451 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to the 16th power and some of them are odd: z has terms in r^3, r^5 and
  so on.
- The table was read by an AI from the text of the patent and traced before it was taken.
