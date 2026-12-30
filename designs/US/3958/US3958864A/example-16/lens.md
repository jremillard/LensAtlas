# Camera lens, 11 elements, 1 mm, f/2.1

- lens: US3958864A/example-16
- source: US3958864A
- example: Example 16 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 11 elements and one aspheric surface. The focal length is 1 mm at f/2.1, with
a half field of 39 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0853 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 39 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.5 | 0.085 | 1.717 | element 1 |
| 2 | 0.91 | 0.475 | air |  |
| 3 | -3.5 | 0.06 | 1.621 | element 2 |
| 4 | 159 | 0.21 | air |  |
| 5 | -26.909 | 0.12 | 1.788 | element 3 |
| 6 | -2.4 | 0.1636 | air |  |
| 7 | 0.9097 | 0.0708 | 1.788 | element 4 |
| 8 | 0.669 | 0.32548 | air |  |
| 9 | 1.067 | 0.305 | 1.744 | element 5 |
| 10 | -0.9097 | 0.079 | 1.58 | element 6 |
| 11 | 15.9 | 0.0754 | air |  |
| 12 | -6.885 | 0.108 | 1.57 | element 7 |
| 13 | -1.955 | 0.1706 | air |  |
| 14 | -0.992 | 0.223 | 1.733 | element 8 |
| 15 | -1.067 | 0.06 | 1.823 | element 9 |
| 16 | 2.088 | 0.05 | air |  |
| 17 | 26.909 | 0.11 | 1.788 | element 10, asphere |
| 18 | -1.207 | 0.001 | air |  |
| 19 | -3.004 | 0.09591 | 1.788 | element 11 |
| 20 | -1.06212 | 1.3451 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

| surface | K | A4 |
|---|---|---|
| 17 | -1 | -1.645779E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 16 in text.md |
| bf | paraxial focus from the last surface |  | 1.3451 | mm | 0.006 | printed | Example 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Asphere: surface 17; the text gives the coefficients of the front surface of this lens in a table
  of its own, behind the lens tables. The sagitta is c_1 H² + c_2 H⁴ + c_3 H⁶ and so on, where c_1
  is the reciprocal of twice the vertex radius. That is a parabola with added terms, so K is -1 and
  A4, A6 and so on are the printed c_2, c_3 and so on.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
