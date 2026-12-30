# Zoom projection lens for three panels, 28.7-37.3 mm, F/1.7-2, table 3

- lens: US6942347B2/example-3
- source: US6942347B2
- example: Table 3, in text.md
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
| 1 | 28.72 | 1.7 | 23.5 | 12.36 | 2.13 | 4.04 | 6.03 | 0.5 |
| 2 | 33.24 | not given | not given | 5.73 | 1.56 | 4.78 | 6.52 | 6.47 |
| 3 | 37.33 | 2 | 18.5 | 0.73 | 1.25 | 5.66 | 6.29 | 11.12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 167.569 | 4.06 | 1.51633/64.1 |  |
| 2 | -125.839 | 0.2 | air |  |
| 3 | 91.825 | 1.6 | 1.51633/64.1 |  |
| 4 | 26.308 | 7.95 | air |  |
| 5 | -40.756 | 1.35 | 1.51633/64.1 |  |
| 6 | 40.755 | 7.38 | air |  |
| 7 | 87.606 | 2.62 | 1.83400/37.2 |  |
| 8 | -444.927 | d8 | air |  |
| 9 | 61.367 | 3.9 | 1.80610/40.9 |  |
| 10 | -73.758 | 1 | air |  |
| 11 | -41.435 | 1.1 | 1.84666/23.8 |  |
| 12 | -83.791 | d12 | air |  |
| 13 | 43.75 | 6.08 | 1.69680/55.5 |  |
| 14 | -79.634 | d14 | air |  |
| 15 | infinity | 3.64 | air | stop |
| 16 | -156.812 | 0.95 | 1.51742/52.4 |  |
| 17 | 23.088 | d17 | air |  |
| 18 | -18.035 | 1.2 | 1.78472/25.7 |  |
| 19 | 37.206 | 6.23 | 1.65844/50.9 |  |
| 20 | -23.156 | 0.2 | air |  |
| 21 | -120.966 | 2.82 | 1.83400/37.2 |  |
| 22 | -40.07 | d22 | air |  |
| 23 | 51.806 | 4.62 | 1.79952/42.2 |  |
| 24 | -3785.017 | 3 | air |  |
| 25 | infinity | 35 | 1.51633/64.1 | prism |
| 26 | infinity | 0.2 | air |  |
| 27 | 91.42 | 2 | 1.83400/37.2 |  |
| 28 | infinity | 5.821661 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.72 | mm | 0.115 | printed | Table 3 |
| f_2 | focal length | position 2 | 33.24 | mm | 0.133 | printed | Table 3 |
| f_3 | focal length | position 3 | 37.33 | mm | 0.149 | printed | Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number 1.7 to 2 and the full field 47 to 37 degrees, for the short and the
  long end.
- The table was read by an AI from the text of the patent and traced before it was taken.
