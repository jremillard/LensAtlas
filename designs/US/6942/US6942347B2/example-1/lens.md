# Zoom projection lens for three panels, 28.7-37.3 mm, F/1.7-2, table 1

- lens: US6942347B2/example-1
- source: US6942347B2
- example: Table 1, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: see the table
- f_number: see the table
- half_field_deg: see the table
- wavelength_um: 0.5876
- reading: AI

## Description

A bright zoom lens for a projector with three liquid crystal panels of 0.7 inch, by Canon. A prism
of three blocks behind the lens joins the colors, and the last lens stands behind the prism, right
in front of the panel.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d12 | d14 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.72 | 1.7 | 23.5 | 13.05 | 6.49 | 1.28 | 5.75 | 0.5 |
| 2 | 33.28 | not given | not given | 5.98 | 6.51 | 1.87 | 6.08 | 6.62 |
| 3 | 37.32 | 2 | 18.5 | 0.65 | 6.83 | 2.56 | 5.85 | 11.17 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 236.89 | 3.63 | 1.51633/64.1 |  |
| 2 | -121.47 | 0.2 | air |  |
| 3 | 120.213 | 1.6 | 1.60311/60.6 |  |
| 4 | 29.385 | 7.5 | air |  |
| 5 | -41.923 | 1.35 | 1.51823/58.9 |  |
| 6 | 41.922 | 6.08 | air |  |
| 7 | 90.81 | 3 | 1.83400/37.2 |  |
| 8 | -194.97 | d8 | air |  |
| 9 | 52.2 | 4.3 | 1.79952/42.2 |  |
| 10 | -67.5 | 0.79 | air |  |
| 11 | -42.972 | 1.1 | 1.84666/23.8 |  |
| 12 | -84.703 | d12 | air |  |
| 13 | 40.775 | 5.61 | 1.69680/55.5 |  |
| 14 | -74.567 | d14 | air |  |
| 15 | infinity | 4.3 | air | stop |
| 16 | -78.041 | 0.95 | 1.51742/52.4 |  |
| 17 | 22.227 | d17 | air |  |
| 18 | -17.501 | 1.2 | 1.80518/25.4 |  |
| 19 | 39.858 | 5.88 | 1.63854/55.4 |  |
| 20 | -23.92 | 0.2 | air |  |
| 21 | -76.258 | 2.87 | 1.83400/37.2 |  |
| 22 | -32.382 | d22 | air |  |
| 23 | 55.523 | 4.3 | 1.80610/40.9 |  |
| 24 | -276.575 | 3 | air |  |
| 25 | infinity | 35 | 1.62299/58.2 | prism |
| 26 | infinity | 0.2 | air |  |
| 27 | 91.626 | 2 | 1.83400/37.2 |  |
| 28 | infinity | 5.856912 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.72 | mm | 0.115 | printed | Table 1 |
| f_2 | focal length | position 2 | 33.28 | mm | 0.133 | printed | Table 1 |
| f_3 | focal length | position 3 | 37.32 | mm | 0.149 | printed | Table 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number 1.7 to 2 and the full field 47 to 37 degrees, for the short and the
  long end.
- The table was read by an AI from the text of the patent and traced before it was taken.
