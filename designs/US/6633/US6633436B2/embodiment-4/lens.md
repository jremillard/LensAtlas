# Zoom lens for a projector, 14 elements, 32.36 to 41.75 mm, f/2.3 to 2.6

- lens: US6633436B2/embodiment-4
- source: US6633436B2
- example: Embodiment 4, in text.md
- type: zoom projection lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 32.36 to 41.75
- f_number: 2.3 to 2.6
- half_field_deg: 23.55 to 20.1
- wavelength_um: 0.5876
- reading: AI

## Description

A bright zoom lens by Canon for a projector with three liquid crystal panels. Six groups: the first
and the last stand still, the four between them move. The first group is negative, so there is room
behind the lens for the prism that joins the red, green and blue pictures. 14 elements, all
spherical.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 | d20 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 32.36 | 2.3 | 23.55 | 11.5 | 15.26 | 2.28 | 8.08 | 0.47 | 2.1903 |
| 2 | 37.05 | not given | not given | 6.13 | 14.27 | 5.88 | 7.29 | 4.01 | 2.1914 |
| 3 | 41.75 | 2.6 | 20.1 | 1.87 | 13.08 | 9.73 | 6.81 | 6.11 | 2.1849 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 125.378 | 4.15 | 1.83876 / 37.2 | element 1 |
| 2 | -953.454 | 0.15 | air |  |
| 3 | 158.633 | 2.33 | 1.60524 / 60.6 | element 2 |
| 4 | 27.61 | 11.03 | air |  |
| 5 | -49.632 | 1.94 | 1.60524 / 60.6 | element 3 |
| 6 | -4927.091 | d6 | air |  |
| 7 | -211.295 | 1.68 | 1.81185 / 25.4 | element 4 |
| 8 | 65.824 | 1.99 | air |  |
| 9 | 180.771 | 5.34 | 1.81028 / 40.9 | element 5 |
| 10 | -55.791 | 0.34 | air |  |
| 11 | 34.522 | 6.26 | 1.80354 / 42.2 | element 6 |
| 12 | 1696.707 | 0.13 | air |  |
| 13 | 35.302 | 1.68 | 1.51805 / 64.1 | element 7 |
| 14 | 28.48 | d14 | air |  |
| 15 | infinity | 2.12 | air | stop |
| 16 | 215.496 | 4.71 | 1.69948 / 55.5 | element 8 |
| 17 | -21.146 | 2.35 | 1.83876 / 37.2 | element 9 |
| 18 | -57.864 | d18 | air |  |
| 19 | 111.531 | 1.07 | 1.60856 / 43.7 | element 10 |
| 20 | 27.862 | d20 | air |  |
| 21 | -16.509 | 2.01 | 1.70386 / 30.1 | element 11 |
| 22 | 70.75 | 7.55 | 1.48898 / 70.2 | element 12 |
| 23 | -24.602 | 0.13 | air |  |
| 24 | -16229.5 | 5.96 | 1.66120 / 50.9 | element 13 |
| 25 | -37.888 | d25 | air |  |
| 26 | 78.18 | 6.93 | 1.72350 / 43.7 | element 14 |
| 27 | -88.91 | 10.07 | air |  |
| 28 | infinity | 32.4 | 1.51805 / 64.1 | prism that joins the three colors |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 32.36 | mm | 0.129 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 37.05 | mm | 0.148 | printed | Table 4 in text.md |
| f_3 | focal length | position 3 | 41.75 | mm | 0.167 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the image. The last thickness is calculated. It is
  2.190, 2.191 and 2.185 mm at the three positions: the last group stands still and the image stays
  in place, which supports the table.
- F-number and half field of the middle position are not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
- The patent says that its indices are for the d line. In embodiments 1 to 5 they are those of the
  e line (546.1 nm): 1.69948 / 55.5 is the glass that embodiments 9 and 12 print as 1.69680 / 55.5.
  The focal lengths change by less than 0.1 percent with it.
