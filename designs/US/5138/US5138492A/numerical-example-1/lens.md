# Video lens, 10 elements, 1 to 5.7 mm, f/1.85 to 2.62

- lens: US5138492A/numerical-example-1
- source: US5138492A
- example: Numerical Example 1 in text.md
- type: video lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.85 to 2.62
- half_field_deg: 28.05 to 5.35
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens suppressing
fluctuation of aberration". It has 10 elements and 2 aspheric surfaces. The focal length is 1 to 5.7
mm at f/1.85 to 2.62, with a half field of 28.05 to 5.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 28.05 | 0.13 | 1.89 | 0.84 | 0.554699 |
| 2 | 2.63 | not given | not given | 1.18 | 0.84 | 0.37 | 1.025008 |
| 3 | 5.7 | 2.62 | 5.35 | 1.79 | 0.23 | 0.84 | 0.5520597 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.4131 | 0.1414 | 1.80518 / 25.4 | element 1 |
| 2 | 2.71 | 0.5824 | 1.60311 / 60.7 | element 2 |
| 3 | -15.678 | 0.0333 | air |  |
| 4 | 2.4161 | 0.3577 | 1.804 / 46.6 | element 3 |
| 5 | 8.0393 | d5 | air |  |
| 6 | 9.604 | 0.0832 | 1.883 / 40.8 | element 4 |
| 7 | 0.7999 | 0.3796 | air |  |
| 8 | -1.2229 | 0.0832 | 1.51742 / 52.4 | element 5 |
| 9 | 1.2229 | 0.2829 | 1.84666 / 23.8 | element 6 |
| 10 | -232.4816 | d10 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 1.692 | 0.4825 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -8.8137 | d13 | air |  |
| 14 | 2.6582 | 0.0832 | 1.84666 / 23.8 | element 8 |
| 15 | 1.0999 | 0.0408 | air |  |
| 16 | 1.2824 | 0.624 | 1.58313 / 59.4 | element 9 |
| 17 | -2.165 | 0.8319 | air | asphere |
| 18 | infinity | 1.0815 | 1.51633 / 64.1 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -4.927E-02 | -4.3994E-03 | -7.4853E-03 |
| 17 | 0 | -4.7561E-03 | 6.7827E-03 | -1.1136E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 1 in text.md |
| f_2 | focal length | position 2 | 2.63 | mm | 0.0105 | printed | Numerical Example 1 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0228 | printed | Numerical Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Doubtful values:** a ray tracer gives other values than these: `f_2` (calculated 2.6451). The
  printed focal lengths are rounded or belong to slightly other spaces.
- The patent gives the lens scaled to the shortest focal length 1; the numbers are entered as mm.
- In the text the indices from N7 on stand one line too high, at the space in front of their lens (a
  plane stop with an index, for example). They are moved to the lens behind it, as in numerical
  example 4, where the lines are right.
- B, C and D are the aspheric terms of 4th, 6th and 8th order; R_0 is the radius at the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
