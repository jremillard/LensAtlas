# Zoom projection lens, 14 elements, 21.8 to 31.9 mm, f/1.85 to 2.65

- lens: US7576921B2/example-5
- source: US7576921B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: finite
- focal_length_mm: 21.786 to 32.222
- f_number: 1.85 to 2.65
- half_field_deg: 29.2 to 20.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 14 elements and 2 aspheric surfaces. The focal length is 21.8 to 31.9 mm at f/1.85 to 2.65,
with a half field of 29.2 degrees at the wide end. The last block of glass stands for the prism and
the cover glass of the display.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 16. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d8 | d10 | d16 | d24 | d30 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 21.8 | 2100 | 1.85 | 29.2 | 6.67 | 30.33 | 27.87 | 1.7 | 0.5 | 4.848685 |
| 2 | 27.992 | 2100 | not given | not given | 6.67 | 12.57 | 24.05 | 10.81 | 12.98 | 4.846057 |
| 3 | 32 | 2100 | 2.65 | 20.9 | 6.67 | 4 | 17.53 | 20.29 | 18.58 | 4.859695 |
| 4 | 21.976 | 1200 | not given | not given | 6.9 | 29.66 | 27.87 | 1.7 | 0.5 | 4.851306 |
| 5 | 21.786 | 8700 | not given | not given | 6.42 | 31.06 | 27.87 | 1.7 | 0.5 | 4.852923 |
| 6 | 32.222 | 1200 | not given | not given | 6.9 | 3.32 | 17.53 | 20.29 | 18.58 | 4.869805 |
| 7 | 31.903 | 8700 | not given | not given | 6.42 | 4.73 | 17.53 | 20.29 | 18.58 | 4.86878 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.847 | 2.32 | 1.805 / 25.4 | element 1 |
| 2 | 20.53 | 7.06 | air |  |
| 3 | 283.819 | 3.16 | 1.529 / 55.8 | element 2, asphere |
| 4 | 41.975 | 10.93 | air | asphere |
| 5 | -25.721 | 1.99 | 1.487 / 70.2 | element 3 |
| 6 | -365.063 | d6 | air |  |
| 7 | -356.435 | 5.46 | 1.834 / 37.1 | element 4 |
| 8 | -46.567 | d8 | air |  |
| 9 | 53.451 | 4.3 | 1.834 / 37.1 | element 5 |
| 10 | -1350.928 | d10 | air |  |
| 11 | 124.166 | 5.08 | 1.487 / 70.2 | element 6 |
| 12 | -23.86 | 1.5 | 1.772 / 49.5 | element 7 |
| 13 | -196.907 | 2.03 | air |  |
| 14 | -37.103 | 2.23 | 1.772 / 49.5 | element 8 |
| 15 | -27.752 | 0.5 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | -84.481 | 1.1 | 1.698 / 30.1 | element 9 |
| 18 | 21.035 | 6.42 | 1.487 / 70.2 | element 10 |
| 19 | -36.463 | 2.44 | air |  |
| 20 | -21.176 | 1.4 | 1.834 / 37.1 | element 11 |
| 21 | 99.485 | 6.47 | 1.487 / 70.2 | element 12 |
| 22 | -30.133 | 0.71 | air |  |
| 23 | 163.023 | 8.81 | 1.496 / 81.5 | element 13 |
| 24 | -29.998 | d24 | air |  |
| 25 | 83.7 | 4.02 | 1.805 / 25.4 | element 14 |
| 26 | -278.349 | 1.5 | air |  |
| 27 | infinity | 32.76 | 1.516 / 64.1 | glass block or cover glass |
| 28 | infinity | 5 | air |  |
| 29 | infinity | 21 | 1.672 / 32.2 | glass block or cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.927E-05 | -1.468E-07 | 3.81E-10 | -4.464E-13 | 1.105E-16 |
| 4 | 0 | 4.362E-05 | -1.44E-07 | 2.205E-10 | 2.38E-13 | -1.353E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.8 | mm | 0.098 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 32 | mm | 0.128 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are for a screen 2.1 m away. Positions 4 to 7 are the focus settings of the wide
  and the long end, for the near and the far object distance.
- Indices are printed with three decimals only.
- Surface 16 is a plane without glass in the middle of the lens that moves with the zoom. The text
  does not call it the stop, but it stands where a stop would be.
- Surface 11 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
