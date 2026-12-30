# Zoom lens, 13 elements, 20.497 to 33.9999 mm, f/2.89

- lens: US5276553A/embodiment-2
- source: US5276553A
- example: Embodiment 2, table 2 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.497 to 33.9999
- f_number: 2.89
- half_field_deg: 46.55 to 32.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Ultra wide angle zoom lens". It has 13 elements
and 1 aspheric surface. The focal length is 20.497 to 33.9999 mm at f/2.89, with a half field of
46.55 to 32.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d9 | d11 | d14 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.497 | 2.89 | 46.55 | 17.3048 | 3.0183 | 4.0061 | 9.0001 | 38.5766 |
| 2 | 27.9999 | 2.89 | not given | 5.8691 | 3.0183 | 8.5111 | 4.4951 | 45.0123 |
| 3 | 33.9999 | 2.89 | 32.3 | 0.9809 | 3.0183 | 11.9935 | 1.0127 | 49.987 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.314 | 2.5 | 1.77279 / 49.4 | element 1, asphere |
| 2 | 19.154 | 12 | air |  |
| 3 | -129.593 | 2 | 1.78797 / 47.5 | element 2 |
| 4 | 38.07 | 6 | air |  |
| 5 | 48.935 | 3.5 | 1.75692 / 31.6 | element 3 |
| 6 | 263.174 | d6 | air |  |
| 7 | 48.905 | 1.2 | 1.71736 / 29.5 | element 4 |
| 8 | 26.438 | 5.5 | 1.5186 / 69.9 | element 5 |
| 9 | -57.804 | d9 | air |  |
| 10 | 44.322 | 3 | 1.74443 / 49.5 | element 6 |
| 11 | 288.035 | d11 | air |  |
| 12 | -64.082 | 2 | 1.78797 / 47.5 | element 7 |
| 13 | 20.843 | 3.2 | 1.78472 / 25.8 | element 8 |
| 14 | 102.53 | d14 | air |  |
| 15 | 24.674 | 3 | 1.717 / 48.1 | element 9 |
| 16 | 102.662 | 1 | air |  |
| 17 | 172.001 | 2 | 1.79504 / 28.6 | element 10 |
| 18 | 24.356 | 3 | air |  |
| 19 | -325.772 | 3.5 | 1.744 / 45 | element 11 |
| 20 | -42.702 | 0.2 | air |  |
| 21 | 80.208 | 8 | 1.65844 / 50.8 | element 12 |
| 22 | -19.385 | 1.7 | 1.86074 / 23 | element 13 |
| 23 | -47.235 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 4.166E-06 | 4.635E-09 | -6.433E-12 | 1.16E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.497 | mm | 0.082 | printed | Embodiment 2, table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 38.5766 | mm | 0.02 | printed | Embodiment 2, table 2 in text.md |
| f_2 | focal length | position 2 | 27.9999 | mm | 0.112 | printed | Embodiment 2, table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 45.0123 | mm | 0.02 | printed | Embodiment 2, table 2 in text.md |
| f_3 | focal length | position 3 | 33.9999 | mm | 0.136 | printed | Embodiment 2, table 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 49.987 | mm | 0.02 | printed | Embodiment 2, table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent uses a formula in which K = 1 is a sphere; its K is reduced by 1 here.
- The thickness behind surface 13 is printed as 1.20. Used here: 3.20. With it all three focal
  lengths and all three image distances follow to 0.01 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The text puts the diaphragm between the second and the third lens group (surfaces 11 and 12),
  without a distance.
