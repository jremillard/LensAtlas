# Zoom projection lens, 15 elements, 21.83 to 32.1 mm, f/1.85 to 2.63

- lens: US7576921B2/example-3
- source: US7576921B2
- example: Table 3 in text.md
- type: zoom projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: finite
- focal_length_mm: 21.83 to 32.137
- f_number: 1.85 to 2.63
- half_field_deg: 29.5 to 21
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 15 elements and 3 aspheric surfaces. The focal length is 21.83 to 32.1 mm at f/1.85 to 2.63,
with a half field of 29.5 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 18. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d9 | d11 | d13 | d15 | d18 | d26 | d32 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 21.83 | 2100 | 1.85 | 29.5 | 2.8 | 13.44 | 24.48 | 26.29 | 2.22 | 0.5 | 5.02985 |
| 2 | 26.545 | 2100 | not given | not given | 2.8 | 4.62 | 22.52 | 21.23 | 11.9 | 6.66 | 5.063278 |
| 3 | 31.98 | 2100 | 2.63 | 21 | 2.8 | 1.41 | 9.73 | 24.44 | 14.77 | 16.58 | 5.108196 |
| 4 | 21.95 | 1200 | not given | not given | 3.16 | 13.03 | 24.48 | 26.29 | 2.22 | 0.5 | 5.040651 |
| 5 | 21.92 | 9000 | not given | not given | 2.46 | 13.8 | 24.48 | 26.29 | 2.22 | 0.5 | 5.0231 |
| 6 | 32.137 | 1200 | not given | not given | 3.16 | 1 | 9.73 | 24.44 | 14.77 | 16.58 | 5.131354 |
| 7 | 32.095 | 9000 | not given | not given | 2.46 | 1.77 | 9.73 | 24.44 | 14.77 | 16.58 | 5.093725 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.158 | 4.09 | 1.487 / 70.2 | element 1 |
| 2 | -245.483 | 0.4 | air |  |
| 3 | 76.847 | 0.05 | 1.579 / 39.9 | element 2, asphere |
| 4 | 69.745 | 2.6 | 1.806 / 33.2 | element 3 |
| 5 | 28.632 | 8.71 | air |  |
| 6 | 350 | 3.6 | 1.696 / 55.5 | element 4 |
| 7 | 29.071 | 12.27 | air |  |
| 8 | -21.765 | 2 | 1.487 / 70.2 | element 5 |
| 9 | -43.671 | d9 | air |  |
| 10 | -32.725 | 3.78 | 1.806 / 40.9 | element 6 |
| 11 | -28.57 | d11 | air |  |
| 12 | 137.206 | 4.23 | 1.834 / 37.1 | element 7 |
| 13 | -109.678 | d13 | air |  |
| 14 | 40.509 | 4.75 | 1.487 / 70.2 | element 8 |
| 15 | 328.101 | d15 | air |  |
| 16 | 756.599 | 2.71 | 1.583 / 59.3 | element 9, asphere |
| 17 | -73.676 | 0.5 | air | asphere |
| 18 | infinity | d18 | air |  |
| 19 | -53.227 | 1.1 | 1.834 / 37.1 | element 10 |
| 20 | 24.281 | 7.94 | 1.496 / 81.5 | element 11 |
| 21 | -22.813 | 1.46 | air |  |
| 22 | -20.629 | 1.4 | 1.834 / 37.1 | element 12 |
| 23 | 121.915 | 5.92 | 1.622 / 58.1 | element 13 |
| 24 | -37.914 | 0.5 | air |  |
| 25 | 142.258 | 8.96 | 1.487 / 70.2 | element 14 |
| 26 | -29.952 | d26 | air |  |
| 27 | 69.883 | 3.3 | 1.805 / 25.4 | element 15 |
| 28 | 358.487 | 1.5 | air |  |
| 29 | infinity | 32.76 | 1.516 / 64.1 | glass block or cover glass |
| 30 | infinity | 5 | air |  |
| 31 | infinity | 21 | 1.672 / 32.2 | glass block or cover glass |
| 32 | infinity | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.283E-06 | -1.004E-09 | -1.424E-12 | 3.264E-15 | -3.502E-18 |
| 16 | 0 | -4.623E-06 | 5.451E-09 | -1.677E-10 | 1.215E-12 | -2.802E-15 |
| 17 | 0 | -2.353E-06 | 8.993E-09 | -1.912E-10 | 1.45E-12 | -3.511E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.83 | mm | 0.12 | printed | Table 3 in text.md |
| f_3 | focal length | position 3 | 31.98 | mm | 0.15 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are for a screen 2.1 m away. Positions 4 to 7 are the focus settings of the wide
  and the long end, for the near and the far object distance.
- Indices are printed with three decimals only.
- Surface 18 is a plane without glass in the middle of the lens that moves with the zoom. The text
  does not call it the stop, but it stands where a stop would be.
- Surface 15 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
