# Zoom lens, 13 elements, 15.5 to 27.3 mm, f/2.9 to 3.6

- lens: US5321553A/embodiment-5
- source: US5321553A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 15.5 to 27.3
- f_number: 2.9 to 3.6
- half_field_deg: 55.03 to 37.95
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens". It has 13 elements and 1 aspheric
surface. The focal length is 15.5 to 27.3 mm at f/2.9 to 3.6, with a half field of 55.03 to 37.95
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 14. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 15.5 | 2.9 | 55.03 | 24.149 | 3.125 | 8.122 | 37.773 |
| 2 | 24 | not given | not given | 6.722 | 8.179 | 3.068 | 46.9625 |
| 3 | 27.3 | 3.6 | 37.95 | 3.46 | 10.087 | 1.16 | 50.432 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.913 | 2.5 | 1.78797 / 47.47 | element 1 |
| 2 | 15.754 | 14.5 | air | asphere |
| 3 | -328.018 | 2 | 1.80218 / 44.7 | element 2 |
| 4 | 34.778 | 4.5 | air |  |
| 5 | 36.438 | 5 | 1.7495 / 35.19 | element 3 |
| 6 | 174.054 | d6 | air |  |
| 7 | 30.163 | 1.2 | 1.80384 / 33.89 | element 4 |
| 8 | 18.063 | 5.2 | 1.4645 / 65.77 | element 5 |
| 9 | -62.648 | 1.407 | air |  |
| 10 | 53.843 | 5 | 1.72 / 50.19 | element 6 |
| 11 | -2680.597 | d11 | air |  |
| 12 | -43.632 | 1.5 | 1.713 / 53.93 | element 7 |
| 13 | 13.83 | 3 | 1.72825 / 28.34 | element 8 |
| 14 | 93.325 | d14 | air |  |
| 15 | 34.869 | 4.5 | 1.50137 / 56.41 | element 9 |
| 16 | -61.169 | 0.5 | air |  |
| 17 | 226.288 | 2 | 1.79504 / 28.57 | element 10 |
| 18 | 31.935 | 2.5 | air |  |
| 19 | -495.542 | 3 | 1.59319 / 67.87 | element 11 |
| 20 | -39.358 | 0.2 | air |  |
| 21 | 122.675 | 8.3 | 1.603 / 65.42 | element 12 |
| 22 | -17.202 | 1.8 | 1.86074 / 23.01 | element 13 |
| 23 | -33.645 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.49 | -4.987E-07 | 7.015E-09 | -2.808E-11 | 5.38E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15.5 | mm | 0.062 | printed | Embodiment 5 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 37.773 | mm | 0.093 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 24 | mm | 0.096 | printed | Embodiment 5 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 46.9625 | mm | 0.144 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 27.3 | mm | 0.109 | printed | Embodiment 5 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.432 | mm | 0.1638 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the text puts the stop S in the third lens unit (surfaces 12 to 14). The distance is not
  printed; behind surface 14 is a guess.
- The thickness of the element behind surface 10 is printed as 2.200. With 5.0 all three focal
  lengths follow to 0.2 % and all three back focal lengths to 0.04 mm (with 2.2 they are off by 2 %
  and 0.6 mm); no other single number does this. The first lens group agrees with the printed focal
  lengths f_A, f_p and f_n of its parts.
- The patent prints kappa = 0.51, which is 1 + K here.
- The table was read by an AI from the text of the patent and traced before it was taken.
