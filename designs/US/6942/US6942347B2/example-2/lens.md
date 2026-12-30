# Zoom projection lens for three panels, 28.7-37.3 mm, F/1.7-2, table 2

- lens: US6942347B2/example-2
- source: US6942347B2
- example: Table 2, in text.md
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
| 1 | 28.73 | 1.7 | 23.5 | 13.03 | 7.11 | 0.83 | 5.97 | 0.5 |
| 2 | 33.32 | not given | not given | 5.92 | 7.02 | 1.12 | 6.88 | 6.48 |
| 3 | 37.32 | 2 | 18.5 | 0.57 | 7.35 | 1.54 | 6.73 | 11.25 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 194.071 | 4.44 | 1.51633/64.1 |  |
| 2 | -105.327 | 0.2 | air |  |
| 3 | 129.897 | 1.6 | 1.48749/70.2 |  |
| 4 | 29.079 | 8.17 | air |  |
| 5 | -38.113 | 1.35 | 1.51633/64.1 |  |
| 6 | 38.112 | 8.84 | air |  |
| 7 | 100.654 | 2.77 | 1.83400/37.2 |  |
| 8 | -249.951 | d8 | air |  |
| 9 | 57.764 | 4.84 | 1.79952/42.2 |  |
| 10 | -49.11 | 0.4 | air |  |
| 11 | -41.778 | 1.1 | 1.84666/23.8 |  |
| 12 | -109.085 | d12 | air |  |
| 13 | 35.219 | 6.48 | 1.69680/55.5 |  |
| 14 | -75.545 | d14 | air |  |
| 15 | infinity | 3.04 | air | stop |
| 16 | -62.942 | 0.95 | 1.51742/52.4 |  |
| 17 | 21.172 | d17 | air |  |
| 18 | -18.322 | 1.2 | 1.74077/27.8 |  |
| 19 | 36.168 | 5.7 | 1.60311/60.6 |  |
| 20 | -23.922 | 0.2 | air |  |
| 21 | -73.979 | 2.55 | 1.83400/37.2 |  |
| 22 | -33.617 | d22 | air |  |
| 23 | 52.999 | 3.68 | 1.78590/44.2 |  |
| 24 | 1634.404 | 2.5 | air |  |
| 25 | infinity | 35 | 1.51633/64.1 | prism |
| 26 | infinity | 0.2 | air |  |
| 27 | 73.458 | 2.5 | 1.83400/37.2 |  |
| 28 | infinity | 5.834999 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.73 | mm | 0.115 | printed | Table 2 |
| f_2 | focal length | position 2 | 33.32 | mm | 0.133 | printed | Table 2 |
| f_3 | focal length | position 3 | 37.32 | mm | 0.149 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius 22: -33.617 is taken, the text has -32.617. With 32.617 the focal lengths are 1.3 to 1.7 %
  too short and the image moves by 0.25 mm when zooming. With 33.617 all three focal lengths fit
  within 0.03 % and the image moves by 0.01 mm.
- The patent prints the F-number 1.7 to 2 and the full field 47 to 37 degrees, for the short and the
  long end.
- The table was read by an AI from the text of the patent and traced before it was taken.
