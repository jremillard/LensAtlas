# Zoom projection lens, 11 elements, 16.77 to 26.75 mm, f/2.23 to 3.01

- lens: US7529036B2/example-5
- source: US7529036B2
- example: Table 5 in text.md
- type: zoom projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.77 to 26.75
- f_number: 2.23 to 3.01
- half_field_deg: 33.6 to 22.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom projection lens by Fujinon for a projector. The rows run from the screen side to the display.
It has 11 elements and 2 aspheric surfaces. The focal length is 16.77 to 26.75 mm at f/2.23 to 3.01,
with a half field of 33.6 degrees at the wide end.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 16.77 | 2.23 | 33.6 | 22.1 | 0.5 | 33.5 | -0.466117 |
| 2 | 21.19 | 2.57 | 27.7 | 12.05 | 2 | 38.83 | -0.5617053 |
| 3 | 26.75 | 3.01 | 22.4 | 4.13 | 4.24 | 45.03 | -0.7176126 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.235 | 5.08 | 1.51633 / 64.1 | element 1 |
| 2 | 1373.58 | 0.5 | air |  |
| 3 | 45.669 | 1.6 | 1.6516 / 58.5 | element 2 |
| 4 | 20.418 | 5.2 | air |  |
| 5 | 88.605 | 1.4 | 1.7 / 48.1 | element 3 |
| 6 | 21.064 | 4.29 | air |  |
| 7 | 277.59 | 3.02 | 1.80518 / 25.4 | element 4 |
| 8 | -72.151 | 1.3 | 1.56384 / 60.7 | element 5 |
| 9 | 39.331 | d9 | air |  |
| 10 | 62.352 | 3.06 | 1.7725 / 49.6 | element 6 |
| 11 | -104.089 | 25.14 | air |  |
| 12 | 36.981 | 3.97 | 1.58913 / 61.2 | element 7 |
| 13 | -32.677 | d13 | air |  |
| 14 | -41.584 | 1.5 | 1.68893 / 31.1 | element 8, asphere |
| 15 | -56.286 | 1.88 | air | asphere |
| 16 | -20.261 | 1.2 | 1.7552 / 27.5 | element 9 |
| 17 | 76.856 | 1.17 | air |  |
| 18 | 195.761 | 3.45 | 1.51633 / 64.1 | element 10 |
| 19 | -33.611 | 0.2 | air |  |
| 20 | -99.172 | 4.13 | 1.58144 / 40.7 | element 11 |
| 21 | -19.618 | d21 | air |  |
| 22 | infinity | 3 | air |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 |
|---|---|---|---|---|---|---|---|---|---|---|
| 14 | -214.9742291 | 1.2848283E-03 | -1.32656E-03 | 4.2384546E-04 | -5.6868538E-05 | 1.5870267E-06 | 3.7294716E-07 | -2.5185763E-08 | -1.3218087E-09 | 1.1750605E-10 |
| 15 | -785.6106211 | 1.2014268E-03 | -1.4252827E-03 | 4.7620427E-04 | -5.7657408E-05 | 7.6298954E-08 | 4.2102703E-07 | 1.8152973E-08 | -7.2324001E-09 | 3.4963421E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.77 | mm | 0.0671 | printed | Table 5 in text.md |
| f_2 | focal length | position 2 | 21.19 | mm | 0.0848 | printed | Table 5 in text.md |
| f_3 | focal length | position 3 | 26.75 | mm | 0.107 | printed | Table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 is next to the place where the chief rays cross the axis at the first position, when
  the light falls on the display in the direction that gives the sharpest picture.
- The table was read by an AI from the text of the patent and traced before it was taken.
