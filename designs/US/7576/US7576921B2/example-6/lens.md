# Zoom projection lens, 14 elements, 21.8 to 31.92 mm, f/1.85 to 2.65

- lens: US7576921B2/example-6
- source: US7576921B2
- example: Table 6 in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 7
- object: finite
- focal_length_mm: 21.795 to 32.213
- f_number: 1.85 to 2.65
- half_field_deg: 29.2 to 20.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Canon for a projector. The rows run from the screen side to the display.
It has 14 elements and 2 aspheric surfaces. The focal length is 21.8 to 31.92 mm at f/1.85 to 2.65,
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
| 1 | 21.8 | 2100 | 1.85 | 29.2 | 6.4 | 31.35 | 27.49 | 1.66 | 0.5 | 4.841385 |
| 2 | 27.986 | 2100 | not given | not given | 6.4 | 13.73 | 23.86 | 10.61 | 12.8 | 4.838574 |
| 3 | 32 | 2100 | 2.65 | 20.9 | 6.4 | 5.19 | 17.79 | 19.7 | 18.33 | 4.843988 |
| 4 | 21.966 | 1200 | not given | not given | 6.62 | 30.72 | 27.49 | 1.66 | 0.5 | 4.849328 |
| 5 | 21.795 | 8700 | not given | not given | 6.17 | 31.97 | 27.49 | 1.66 | 0.5 | 4.84235 |
| 6 | 32.213 | 1200 | not given | not given | 6.62 | 4.55 | 17.79 | 19.7 | 18.33 | 4.865605 |
| 7 | 31.923 | 8700 | not given | not given | 6.17 | 5.81 | 17.79 | 19.7 | 18.33 | 4.846056 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 36.246 | 2.32 | 1.805 / 25.4 | element 1 |
| 2 | 20.318 | 6.78 | air |  |
| 3 | 259.97 | 3.08 | 1.529 / 55.8 | element 2, asphere |
| 4 | 42.461 | 10.99 | air | asphere |
| 5 | -24.883 | 1.9 | 1.487 / 70.2 | element 3 |
| 6 | -233.601 | d6 | air |  |
| 7 | -245.883 | 5.29 | 1.834 / 37.1 | element 4 |
| 8 | -44.059 | d8 | air |  |
| 9 | 52.835 | 4.39 | 1.834 / 37.1 | element 5 |
| 10 | -1296.399 | d10 | air |  |
| 11 | 125.724 | 5.26 | 1.487 / 70.2 | element 6 |
| 12 | -22.813 | 1.5 | 1.772 / 49.5 | element 7 |
| 13 | -176.005 | 1.95 | air |  |
| 14 | -35.433 | 2.27 | 1.772 / 49.5 | element 8 |
| 15 | -26.64 | 0.5 | air |  |
| 16 | infinity | d16 | air |  |
| 17 | -89.618 | 1.1 | 1.698 / 30.1 | element 9 |
| 18 | 20.849 | 6.41 | 1.487 / 70.2 | element 10 |
| 19 | -37.076 | 2.45 | air |  |
| 20 | -21.138 | 1.4 | 1.834 / 37.1 | element 11 |
| 21 | 82.727 | 6.53 | 1.487 / 70.2 | element 12 |
| 22 | -31.105 | 0.5 | air |  |
| 23 | 156.359 | 8.92 | 1.496 / 81.5 | element 13 |
| 24 | -29.459 | d24 | air |  |
| 25 | 86.271 | 4.05 | 1.805 / 25.4 | element 14 |
| 26 | -240.172 | 1.5 | air |  |
| 27 | infinity | 32.76 | 1.516 / 64.1 | glass block or cover glass |
| 28 | infinity | 5 | air |  |
| 29 | infinity | 21 | 1.672 / 32.2 | glass block or cover glass |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 4.89E-05 | -1.455E-07 | 3.812E-10 | -4.415E-13 | 8.228E-17 |
| 4 | 0 | 4.265E-05 | -1.451E-07 | 2.3E-10 | 1.996E-13 | -1.361E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 21.8 | mm | 0.092 | printed | Table 6 in text.md |
| f_3 | focal length | position 3 | 32 | mm | 0.128 | printed | Table 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Positions 1 to 3 are for a screen 2.1 m away. Positions 4 to 7 are the focus settings of the wide
  and the long end, for the near and the far object distance.
- Indices are printed with three decimals only.
- Surface 16 is a plane without glass in the middle of the lens that moves with the zoom. The text
  does not call it the stop, but it stands where a stop would be.
- Surface 10 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
