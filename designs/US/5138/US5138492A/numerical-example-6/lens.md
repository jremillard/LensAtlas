# Video lens, 11 elements, 1 to 5.7 mm, f/2 to 2.6

- lens: US5138492A/numerical-example-6
- source: US5138492A
- example: Numerical Example 6 in text.md
- type: video lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 2 to 2.6
- half_field_deg: 27.7 to 5.3
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens suppressing
fluctuation of aberration". It has 11 elements with spherical surfaces only. The focal length is 1
to 5.7 mm at f/2 to 2.6, with a half field of 27.7 to 5.3 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 2 | 27.7 | 0.15 | 1.87 | 0.93 | 0.5695903 |
| 2 | 3.01 | not given | not given | 1.32 | 0.7 | 0.44 | 1.059184 |
| 3 | 5.7 | 2.6 | 5.3 | 1.83 | 0.19 | 0.93 | 0.5653731 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.4878 | 0.1476 | 1.80518 / 25.4 | element 1 |
| 2 | 2.8084 | 0.6066 | 1.60311 / 60.7 | element 2 |
| 3 | -12.8907 | 0.0328 | air |  |
| 4 | 2.3121 | 0.3607 | 1.804 / 46.6 | element 3 |
| 5 | 6.649 | d5 | air |  |
| 6 | 8.1795 | 0.082 | 1.883 / 40.8 | element 4 |
| 7 | 0.749 | 0.3607 | air |  |
| 8 | -1.1372 | 0.082 | 1.51742 / 52.4 | element 5 |
| 9 | 1.1372 | 0.2623 | 1.80518 / 25.4 | element 6 |
| 10 | -9.0495 | d10 | air |  |
| 11 | infinity | 0.16 | air | stop |
| 12 | 2.1396 | 0.3771 | 1.60311 / 60.7 | element 7 |
| 13 | -4.1992 | d13 | air |  |
| 14 | 12.8171 | 0.0984 | 1.84666 / 23.8 | element 8 |
| 15 | 1.8253 | 0.0328 | air |  |
| 16 | 2.206 | 0.3935 | 1.51633 / 64.1 | element 9 |
| 17 | -1.9023 | 0.0328 | air |  |
| 18 | 3.3465 | 0.2951 | 1.48749 / 70.2 | element 10 |
| 19 | -163.9585 | 0.8198 | air |  |
| 20 | infinity | 0.9182 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 6 in text.md |
| f_2 | focal length | position 2 | 3.01 | mm | 0.012 | printed | Numerical Example 6 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0228 | printed | Numerical Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 2.989). The
  printed focal lengths are rounded or belong to slightly other spaces.
- The patent gives the lens scaled to the shortest focal length 1; the numbers are entered as mm.
- In the text the indices from N7 on stand one line too high, at the space in front of their lens (a
  plane stop with an index, for example). They are moved to the lens behind it, as in numerical
  example 4, where the lines are right.
- This lens has spherical surfaces only and a large spherical aberration at full opening (the light
  at the edge meets the axis 0.4 in front of the focus at the short end). The focal lengths and the
  image that stays in place prove the table; the text itself names an aspheric lens as an
  improvement of this example.
- The table was read by an AI from the text of the patent and traced before it was taken.
