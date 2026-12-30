# Zoom projection lens, 13 elements, 21.79 to 31.85 mm, f/1.85 to 2.63

- lens: US7576921B2/example-1
- source: US7576921B2
- example: Table 1 in text.md
- type: zoom projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: finite
- focal_length_mm: 21.749 to 32.201
- f_number: 1.85 to 2.63
- half_field_deg: 29.5 to 21
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 13 elements and 4 aspheric surfaces. The focal length is 21.79 to 31.85 mm at f/1.85 to 2.63,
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
- Stop: not given in the text. Use surface 15. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | object distance | F-number | half field (deg) | d6 | d8 | d10 | d12 | d15 | d23 | d29 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 21.79 | 2100 | 1.85 | 29.5 | 2 | 17.25 | 27.18 | 22.66 | 1.74 | 0.5 | 5.065797 |
| 2 | 26.612 | 2100 | not given | not given | 2 | 5.79 | 26.08 | 16.18 | 11.65 | 9.63 | 5.111195 |
| 3 | 31.9 | 2100 | 2.63 | 21 | 2 | 0.32 | 16.49 | 17.47 | 14.9 | 20.16 | 5.178128 |
| 4 | 21.988 | 1200 | not given | not given | 2.2 | 16.67 | 27.18 | 22.66 | 1.74 | 0.5 | 5.06857 |
| 5 | 21.749 | 8700 | not given | not given | 1.8 | 17.83 | 27.18 | 22.66 | 1.74 | 0.5 | 5.055566 |
| 6 | 32.201 | 1200 | not given | not given | 2.2 | -0.25 | 16.49 | 17.47 | 14.9 | 20.16 | 5.174365 |
| 7 | 31.847 | 8700 | not given | not given | 1.8 | 0.9 | 16.49 | 17.47 | 14.9 | 20.16 | 5.156193 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.281 | 2.32 | 1.805 / 25.4 | element 1 |
| 2 | 20.39 | 6.31 | air |  |
| 3 | 173.744 | 3.6 | 1.529 / 55.8 | element 2, asphere |
| 4 | 30.994 | 10.35 | air | asphere |
| 5 | -22.72 | 1.9 | 1.487 / 70.2 | element 3 |
| 6 | 590.397 | d6 | air |  |
| 7 | 431.325 | 6.38 | 1.612 / 37 | element 4 |
| 8 | -35.434 | d8 | air |  |
| 9 | 152.532 | 3.37 | 1.834 / 37.1 | element 5 |
| 10 | -170.845 | d10 | air |  |
| 11 | 40.304 | 4.69 | 1.516 / 64.1 | element 6 |
| 12 | 804.656 | d12 | air |  |
| 13 | -137.453 | 2.17 | 1.583 / 59.3 | element 7, asphere |
| 14 | -67.225 | 0.5 | air | asphere |
| 15 | infinity | d15 | air |  |
| 16 | -82.657 | 1.1 | 1.834 / 37.1 | element 8 |
| 17 | 22.6 | 7.44 | 1.496 / 81.5 | element 9 |
| 18 | -24.365 | 1.67 | air |  |
| 19 | -20.49 | 1.4 | 1.834 / 37.1 | element 10 |
| 20 | 47.51 | 6.98 | 1.622 / 58.1 | element 11 |
| 21 | -39.76 | 0.5 | air |  |
| 22 | 114.757 | 9.53 | 1.487 / 70.2 | element 12 |
| 23 | -28.901 | d23 | air |  |
| 24 | 79.636 | 3.46 | 1.805 / 25.4 | element 13 |
| 25 | 12542.577 | 1.5 | air |  |
| 26 | infinity | 32.76 | 1.516 / 64.1 | glass block or cover glass |
| 27 | infinity | 5 | air |  |
| 28 | infinity | 21 | 1.672 / 32.2 | glass block or cover glass |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 2.967E-05 | -9.811E-08 | 3.034E-10 | -4.865E-13 | 2.697E-16 |
| 4 | -1.279 | 2.582E-05 | -1.149E-07 | 3.036E-10 | -4.48E-13 | -2.078E-16 |
| 13 | 0 | -3.879E-06 | 5.625E-09 | -4.265E-11 | 6.893E-13 | -1.596E-15 |
| 14 | 0 | -2.145E-06 | 5.69E-09 | -3.216E-11 | 7.085E-13 | -1.806E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.79 | mm | 0.09 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 31.9 | mm | 0.14 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are for a screen 2.1 m away. Positions 4 to 7 are the focus settings of the wide
  and the long end, for the near and the far object distance.
- Indices are printed with three decimals only.
- Surface 15 is a plane without glass in the middle of the lens that moves with the zoom. The text
  does not call it the stop, but it stands where a stop would be.
- Space d8 is printed as -0.25 for the near setting at the long end. It is kept; the image is then
  in place.
- Surface 13 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
