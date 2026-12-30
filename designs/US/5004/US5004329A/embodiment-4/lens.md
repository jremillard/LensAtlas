# Zoom lens, 11 elements, 36.2 to 101.3 mm, f/4.65 to 6.7

- lens: US5004329A/embodiment-4
- source: US5004329A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.3
- f_number: 4.65 to 6.7
- half_field_deg: 30.95 to 11.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Vari-focal lens system". It has 11
elements and 2 aspheric surfaces. The focal length is 36.2 to 101.3 mm at f/4.65 to 6.7, with a half
field of 30.95 to 11.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.65 | 30.95 | 1.6 | 0.803 | 10.433 | 6.993238 |
| 2 | 60.5 | not given | not given | 9.227 | 0.849 | 4.882 | 21.66191 |
| 3 | 101.3 | 6.7 | 11.9 | 14.087 | 1.27 | 0.8 | 45.74012 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.1772 | 1 | 1.85026 / 32.28 | element 1 |
| 2 | 15.5712 | 0.2 | air |  |
| 3 | 15.168 | 3 | 1.6516 / 58.52 | element 2 |
| 4 | 29.9623 | 0.15 | air |  |
| 5 | 18.4297 | 2.8 | 1.60311 / 60.7 | element 3 |
| 6 | 43.3409 | d6 | air |  |
| 7 | -16.3694 | 0.8 | 1.7725 / 49.66 | element 4 |
| 8 | 41.7129 | 0.4 | air |  |
| 9 | 59.2447 | 2 | 1.84666 / 23.78 | element 5 |
| 10 | -23.6035 | d10 | air |  |
| 11 | infinity | 1 | air |  |
| 12 | 28.6304 | 2.2 | 1.60311 / 60.7 | element 6 |
| 13 | -34.8042 | 0.5 | air |  |
| 14 | -18.282 | 0.8 | 1.78472 / 25.68 | element 7 |
| 15 | 31.5315 | 2.8 | 1.60311 / 60.7 | element 8 |
| 16 | -11.869 | d16 | air | asphere |
| 17 | -17.9521 | 1 | 1.7725 / 49.66 | element 9, asphere |
| 18 | 2431.4757 | 0.15 | air |  |
| 19 | 91.2176 | 3.4 | 1.80518 / 25.43 | element 10 |
| 20 | -32.1803 | 4.2 | air |  |
| 21 | -12.276 | 1.2 | 1.7725 / 49.66 | element 11 |
| 22 | -34.1634 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 16 | -1.9641 | -6.4429E-05 | 2.5409E-07 |
| 17 | -6.7912 | -6.3682E-05 | 9.0433E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 60.5 | mm | 0.242 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 101.3 | mm | 0.405 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the term A6 of surface 17 is +0.90433E-6, the patent text has -0.90433E-6. Of
  all sign sets of the two aspheres only this one brings the light to one point on the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
