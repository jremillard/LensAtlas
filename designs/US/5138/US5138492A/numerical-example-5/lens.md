# Video lens, 11 elements, 1 to 5.7 mm, f/2 to 2.6

- lens: US5138492A/numerical-example-5
- source: US5138492A
- example: Numerical Example 5 in text.md
- type: video lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 2 to 2.6
- half_field_deg: 27.9 to 5.3
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens suppressing
fluctuation of aberration". It has 11 elements with spherical surfaces only. The focal length is 1
to 5.7 mm at f/2 to 2.6, with a half field of 27.9 to 5.3 degrees. The table gives 3 positions.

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
| 1 | 1 | 2 | 27.9 | 0.17 | 1.85 | 0.89 | 0.6007436 |
| 2 | 3.01 | not given | not given | 1.32 | 0.7 | 0.41 | 1.082493 |
| 3 | 5.7 | 2.6 | 5.3 | 1.82 | 0.2 | 0.89 | 0.5941515 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.3049 | 0.1488 | 1.80518 / 25.4 | element 1 |
| 2 | 2.783 | 0.6116 | 1.60311 / 60.7 | element 2 |
| 3 | -12.9949 | 0.0331 | air |  |
| 4 | 2.3031 | 0.3636 | 1.804 / 46.6 | element 3 |
| 5 | 6.6979 | d5 | air |  |
| 6 | 8.9137 | 0.0826 | 1.883 / 40.8 | element 4 |
| 7 | 0.7458 | 0.3636 | air |  |
| 8 | -1.1326 | 0.0826 | 1.51742 / 52.4 | element 5 |
| 9 | 1.1326 | 0.2645 | 1.80518 / 25.4 | element 6 |
| 10 | -9.6896 | d10 | air |  |
| 11 | infinity | 0.16 | air | stop |
| 12 | 2.1786 | 0.3802 | 1.60311 / 60.7 | element 7 |
| 13 | -4.2399 | d13 | air |  |
| 14 | 12.5128 | 0.0992 | 1.84666 / 23.8 | element 8 |
| 15 | 1.8552 | 0.0331 | air |  |
| 16 | 2.235 | 0.3967 | 1.51633 / 64.1 | element 9 |
| 17 | -1.9166 | 0.0331 | air |  |
| 18 | 3.2984 | 0.2975 | 1.48749 / 70.2 | element 10 |
| 19 | -165.2843 | 0.8264 | air |  |
| 20 | infinity | 0.9256 | 1.51633 / 64.1 | element 11 |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 5 in text.md |
| f_2 | focal length | position 2 | 3.01 | mm | 0.012 | printed | Numerical Example 5 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0228 | printed | Numerical Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_3` (calculated 5.7299). The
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
