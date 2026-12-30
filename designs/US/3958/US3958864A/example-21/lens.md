# Camera lens, 9 elements, 1 mm, f/2

- lens: US3958864A/example-21
- source: US3958864A
- example: Example 21 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- half_field_deg: 40
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 9 elements and one aspheric surface. The focal length is 1 mm at f/2, with a
half field of 40 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.125955 behind surface 11, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.89012 | 0.085099 | 1.713 / 53.85 | element 1 |
| 2 | 1.09793 | 0.354786 | air |  |
| 3 | 15.69091 | 0.425843 | 1.69895 / 30.06 | element 2 |
| 4 | -3.02092 | 0.002124 | air |  |
| 5 | 1.19673 | 0.160708 | 1.78831 / 47.37 | element 3 |
| 6 | 0.60664 | 0.299594 | air |  |
| 7 | 1.07641 | 0.324029 | 1.744 / 44.77 | element 4 |
| 8 | -0.74046 | 0.346817 | 1.60342 / 38.02 | element 5 |
| 9 | 2.68377 | 0.068552 | air |  |
| 10 | -2.24088 | 0.094884 | 1.717 / 47.99 | element 6 |
| 11 | -1.03112 | 0.25191 | air |  |
| 12 | -0.59687 | 0.036333 | 1.80518 / 25.43 | element 7 |
| 13 | -12.68244 | 0.032165 | air |  |
| 14 | -2.68675 | 0.119173 | 1.63854 / 55.38 | element 8, asphere |
| 15 | -0.73659 | 0.002336 | air |  |
| 16 | -4.98373 | 0.165864 | 1.78831 / 47.37 | element 9 |
| 17 | -0.85877 | 1.3907 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 14 | -1 | -3.343118E-01 | 4.551811E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 21 in text.md |
| bf | paraxial focus from the last surface |  | 1.3907 | mm | 0.006 | printed | Example 21 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 14; the text gives the coefficients of the front surface of this lens in a table
  of its own, behind the lens tables. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1
  is the reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and
  A4, A6 and so on are the printed c_2, c_3 and so on.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
