# Video lens, 11 elements, 1 to 5.7 mm, f/2 to 2.6

- lens: US5138492A/numerical-example-7
- source: US5138492A
- example: Numerical Example 7 in text.md
- type: video lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 2 to 2.6
- half_field_deg: 25.8 to 4.8
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens suppressing
fluctuation of aberration". It has 11 elements with spherical surfaces only. The focal length is 1
to 5.7 mm at f/2 to 2.6, with a half field of 25.8 to 4.8 degrees. The table gives 3 positions.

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
| 1 | 1 | 2 | 25.8 | 0.25 | 1.66 | 0.79 | 0.6462505 |
| 2 | 3.07 | not given | not given | 1.33 | 0.58 | 0.3 | 1.135654 |
| 3 | 5.7 | 2.6 | 4.8 | 1.79 | 0.12 | 0.79 | 0.6511324 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.7657 | 0.136 | 1.80518 / 25.4 | element 1 |
| 2 | 2.8816 | 0.5589 | 1.60311 / 60.7 | element 2 |
| 3 | -9.0104 | 0.0302 | air |  |
| 4 | 2.185 | 0.3323 | 1.804 / 46.6 | element 3 |
| 5 | 5.7055 | d5 | air |  |
| 6 | 34.3816 | 0.0755 | 1.883 / 40.8 | element 4 |
| 7 | 0.7569 | 0.3323 | air |  |
| 8 | -1.1128 | 0.0755 | 1.51742 / 52.4 | element 5 |
| 9 | 1.1128 | 0.2417 | 1.80518 / 25.4 | element 6 |
| 10 | -10.4031 | d10 | air |  |
| 11 | infinity | 0.16 | air | stop |
| 12 | 1.9442 | 0.3474 | 1.60311 / 60.7 | element 7 |
| 13 | -4.3883 | d13 | air |  |
| 14 | 7.4116 | 0.0906 | 1.84666 / 23.8 | element 8 |
| 15 | 1.6786 | 0.0302 | air |  |
| 16 | 2.0404 | 0.3625 | 1.51633 / 64.1 | element 9 |
| 17 | -1.8139 | 0.0302 | air |  |
| 18 | 3.8459 | 0.2719 | 1.48749 / 70.2 | element 10 |
| 19 | -151.0575 | 0.7553 | air |  |
| 20 | infinity | 0.8459 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 7 in text.md |
| f_2 | focal length | position 2 | 3.07 | mm | 0.0123 | printed | Numerical Example 7 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0228 | printed | Numerical Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 5.6732). The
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
