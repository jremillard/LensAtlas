# Video lens, 10 elements, 1 to 5.7 mm, f/1.85 to 2.61

- lens: US5138492A/numerical-example-2
- source: US5138492A
- example: Numerical Example 2 in text.md
- type: video lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 5.7
- f_number: 1.85 to 2.61
- half_field_deg: 27.7 to 5.25
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens suppressing
fluctuation of aberration". It has 10 elements and 2 aspheric surfaces. The focal length is 1 to 5.7
mm at f/1.85 to 2.61, with a half field of 27.7 to 5.25 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.85 | 27.7 | 0.15 | 1.91 | 0.82 | 0.6276565 |
| 2 | 2.63 | not given | not given | 1.21 | 0.85 | 0.35 | 1.102739 |
| 3 | 5.7 | 2.61 | 5.25 | 1.83 | 0.23 | 0.82 | 0.6251994 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.3624 | 0.1393 | 1.80518 / 25.4 | element 1 |
| 2 | 2.92 | 0.5738 | 1.60311 / 60.7 | element 2 |
| 3 | -10.6103 | 0.0328 | air |  |
| 4 | 2.4791 | 0.3525 | 1.804 / 46.6 | element 3 |
| 5 | 7.9121 | d5 | air |  |
| 6 | 17.0692 | 0.082 | 1.883 / 40.8 | element 4 |
| 7 | 0.8441 | 0.3624 | air |  |
| 8 | -1.2503 | 0.082 | 1.51742 / 52.4 | element 5 |
| 9 | 1.2503 | 0.2787 | 1.84666 / 23.8 | element 6 |
| 10 | -1196.2576 | d10 | air |  |
| 11 | infinity | 0.1967 | air | stop |
| 12 | 1.6027 | 0.4918 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -9.9063 | d13 | air |  |
| 14 | 2.5343 | 0.082 | 1.84666 / 23.8 | element 8 |
| 15 | 1.0621 | 0.0516 | air |  |
| 16 | 1.2989 | 0.623 | 1.58313 / 59.4 | element 9 |
| 17 | -2.104 | 0.8197 | air | asphere |
| 18 | infinity | 0.918 | 1.51633 / 64.1 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -5.8659E-02 | 6.902E-03 | -1.8357E-02 |
| 17 | 0 | -2.0948E-02 | 4.6502E-02 | -1.9803E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 2.63 | mm | 0.0105 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 5.7 | mm | 0.0228 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the lens scaled to the shortest focal length 1; the numbers are entered as mm.
- In the text the indices from N7 on stand one line too high, at the space in front of their lens (a
  plane stop with an index, for example). They are moved to the lens behind it, as in numerical
  example 4, where the lines are right.
- B, C and D are the aspheric terms of 4th, 6th and 8th order; R_0 is the radius at the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
