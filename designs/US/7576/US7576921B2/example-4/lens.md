# Zoom projection lens, 12 elements, 16.74 to 24.4 mm, f/1.95 to 2.6

- lens: US7576921B2/example-4
- source: US7576921B2
- example: Table 4 in text.md
- type: zoom projection lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: finite
- focal_length_mm: 16.675 to 24.754
- f_number: 1.95 to 2.6
- half_field_deg: 31 to 22.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 12 elements and 2 aspheric surfaces. The focal length is 16.74 to 24.4 mm at f/1.95 to 2.6,
with a half field of 31 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 13. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d8 | d10 | d13 | d16 | d21 | d26 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.74 | 2100 | 1.95 | 31 | 5.06 | 19.05 | 44.29 | 0.87 | 1.43 | 2.08 | 10.28315 |
| 2 | 20.386 | 2100 | not given | not given | 5.06 | 8.42 | 40.17 | 5.75 | 3.75 | 9.64 | 10.31232 |
| 3 | 24.53 | 2100 | 2.6 | 22.3 | 5.06 | 1.43 | 31.43 | 11.09 | 4.33 | 19.45 | 10.35886 |
| 4 | 16.908 | 1200 | not given | not given | 5.26 | 18.38 | 44.29 | 0.87 | 1.43 | 2.08 | 10.29432 |
| 5 | 16.675 | 9000 | not given | not given | 4.81 | 19.9 | 44.29 | 0.87 | 1.43 | 2.08 | 10.28262 |
| 6 | 24.754 | 1200 | not given | not given | 5.26 | 0.75 | 31.43 | 11.09 | 4.33 | 19.45 | 10.38939 |
| 7 | 24.401 | 9000 | not given | not given | 4.81 | 2.28 | 31.43 | 11.09 | 4.33 | 19.45 | 10.35772 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.216 | 2.5 | 1.749 / 35.2 | element 1 |
| 2 | 18.693 | 6.47 | air |  |
| 3 | 100 | 2.88 | 1.529 / 55.7 | element 2, asphere |
| 4 | 30.723 | 9.72 | air | asphere |
| 5 | -26.038 | 1.8 | 1.603 / 60.6 | element 3 |
| 6 | 159.909 | d6 | air |  |
| 7 | 551.098 | 6.38 | 1.603 / 38 | element 4 |
| 8 | -35.233 | d8 | air |  |
| 9 | 97.824 | 3.37 | 1.834 / 37.1 | element 5 |
| 10 | -495.963 | d10 | air |  |
| 11 | 39.781 | 4.25 | 1.516 / 64.1 | element 6 |
| 12 | -8480.044 | 14.85 | air |  |
| 13 | infinity | d13 | air |  |
| 14 | 290.288 | 1.8 | 1.834 / 37.1 | element 7 |
| 15 | 20.719 | 5.97 | 1.487 / 70.2 | element 8 |
| 16 | -39.876 | d16 | air |  |
| 17 | -22.238 | 2.06 | 1.834 / 37.1 | element 9 |
| 18 | 45.751 | 5.4 | 1.487 / 70.2 | element 10 |
| 19 | -33.07 | 0.5 | air |  |
| 20 | 83.02 | 8.41 | 1.487 / 70.2 | element 11 |
| 21 | -27.762 | d21 | air |  |
| 22 | 145.159 | 3.35 | 1.784 / 25.6 | element 12 |
| 23 | -124.9 | 1 | air |  |
| 24 | infinity | 33.44 | 1.516 / 64.1 | glass block or cover glass |
| 25 | infinity | 18 | 1.805 / 25.4 | glass block or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 5.546E-05 | -2.429E-07 | 8.648E-10 | -1.629E-12 | 1.095E-15 |
| 4 | 0 | 4.557E-05 | -2.782E-07 | 8.09E-10 | -1.241E-12 | -6.886E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.74 | mm | 0.075 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 24.53 | mm | 0.0981 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are for a screen 2.1 m away. Positions 4 to 7 are the focus settings of the wide
  and the long end, for the near and the far object distance.
- Indices are printed with three decimals only.
- Surface 13 is a plane without glass in the middle of the lens that moves with the zoom. The text
  does not call it the stop, but it stands where a stop would be.
- Surface 12 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
