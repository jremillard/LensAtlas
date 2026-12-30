# Video lens, 10 elements, 1 to 7.6 mm, f/1.8 to 2.6

- lens: US5138492A/numerical-example-4
- source: US5138492A
- example: Numerical Example 4 in text.md
- type: video lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.8 to 2.6
- half_field_deg: 26.65 to 3.78
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Canon Kabushiki Kaisha from the patent "Rear-focus type zoom lens suppressing
fluctuation of aberration". It has 10 elements and 2 aspheric surfaces. The focal length is 1 to 7.6
mm at f/1.8 to 2.6, with a half field of 26.65 to 3.78 degrees. The table gives 3 positions.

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
| 1 | 1 | 1.8 | 26.65 | 0.14 | 2.4 | 1 | 0.7477005 |
| 2 | 3.04 | not given | not given | 1.51 | 1.03 | 0.4 | 1.344834 |
| 3 | 7.6 | 2.6 | 3.78 | 2.32 | 0.22 | 1 | 0.7394953 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.6144 | 0.157 | 1.80518 / 25.4 | element 1 |
| 2 | 2.9617 | 0.8477 | 1.56384 / 60.7 | element 2 |
| 3 | -10.6757 | 0.0314 | air |  |
| 4 | 2.3026 | 0.3061 | 1.6968 / 55.5 | element 3 |
| 5 | 3.6017 | d5 | air |  |
| 6 | 2.8047 | 0.0785 | 1.883 / 40.8 | element 4 |
| 7 | 0.9418 | 0.5207 | air |  |
| 8 | -1.077 | 0.0785 | 1.51633 / 64.1 | element 5 |
| 9 | 1.4881 | 0.2826 | 1.84666 / 23.8 | element 6 |
| 10 | 7.7008 | d10 | air |  |
| 11 | infinity | 0.1884 | air | stop |
| 12 | 1.89563 | 0.471 | 1.58313 / 59.4 | element 7, asphere |
| 13 | -8.0704 | d13 | air |  |
| 14 | 2.1974 | 0.0785 | 1.84666 / 23.8 | element 8 |
| 15 | 1.0608 | 0.0408 | air |  |
| 16 | 1.2237 | 0.5808 | 1.58313 / 59.4 | element 9 |
| 17 | -2.75943 | 0.7378 | air | asphere |
| 18 | infinity | 0.832 | 1.51633 / 64.1 | element 10 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -3.56869E-02 | -5.90038E-03 | -3.52625E-03 |
| 17 | 0 | -1.94325E-02 | 4.79339E-03 | -1.19216E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 3.04 | mm | 0.0122 | printed | Numerical Example 4 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives the lens scaled to the shortest focal length 1; the numbers are entered as mm.
- B, C and D are the aspheric terms of 4th, 6th and 8th order; R_0 is the radius at the axis.
- The table was read by an AI from the text of the patent and traced before it was taken.
