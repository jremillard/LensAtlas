# Zoom lens, 7 elements, 8.25 to 23.4 mm, f/2.88 to 5.19

- lens: US6646815B2/example-7
- source: US6646815B2
- example: Example 7, tables 13 and 14, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.25 to 23.4
- f_number: 2.88 to 5.19
- half_field_deg: 29.7 to 10.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 7 elements and 3 aspheric
surfaces. The focal length is 8.25 to 23.4 mm at f/2.88 to 5.19, with a half field of 29.7 to 10.8
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 8.25 | 2.88 | 29.7 | 17.34 | 7.22 | 0.5 | 3.23807 |
| 2 | 13.9 | not given | not given | 7.51 | 13.99 | 0.57 | 3.234232 |
| 3 | 23.4 | 5.19 | 10.8 | 1.71 | 25.5 | 0.64 | 3.224627 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 352.892 | 1.1 | 1.7725 / 49.6 | element 1 |
| 2 | 7.759 | 4.07 | air | asphere |
| 3 | 15.041 | 2 | 1.84666 / 23.8 | element 2 |
| 4 | 31.135 | d4 | air |  |
| 5 | infinity | 1.4 | air | stop |
| 6 | 10.501 | 3.54 | 1.8061 / 40.9 | element 3, asphere |
| 7 | -153.442 | 0.2 | air |  |
| 8 | 13.935 | 1.79 | 1.7432 / 49.3 | element 4 |
| 9 | -16.479 | 1.12 | 1.80518 / 25.4 | element 5 |
| 10 | 9.574 | 1.32 | air |  |
| 11 | -87.968 | 3.03 | 1.69895 / 30.1 | element 6 |
| 12 | 214.039 | d12 | air | asphere |
| 13 | 27.534 | 2 | 1.72916 / 54.7 | element 7 |
| 14 | -46.977 | d14 | air |  |
| 15 | infinity | 2.97 | 1.51633 / 64.1 | glass block |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.73983 | 9.4365E-06 | 9.9024E-07 | -2.7669E-08 | 2.8153E-10 |
| 6 | -0.207546 | -2.2812E-05 | 2.5032E-07 | -2.2068E-08 | 5.4685E-10 |
| 12 | -863.78 | 4.7474E-04 | 1.2905E-06 | 9.5112E-07 | -3.7423E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.25 | mm | 0.033 | printed | Example 7, tables 13 and 14, in text.md |
| f_2 | focal length | position 2 | 13.9 | mm | 0.0556 | printed | Example 7, tables 13 and 14, in text.md |
| f_3 | focal length | position 3 | 23.4 | mm | 0.0936 | printed | Example 7, tables 13 and 14, in text.md |
| f_group1 | focal length of group 1 | surfaces 1 to 4 | -17.48 | mm | 0.052 | printed | below table 14 in text.md |
| f_group2 | focal length of group 2 | surfaces 6 to 12 | 15.482 | mm | 0.046 | printed | below table 14 in text.md |
| f_group3 | focal length of group 3 | surfaces 13 to 14 | 24.08 | mm | 0.072 | printed | below table 14 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not in the table. The text says that S is the aperture stop, and the
  space A is 1.4 mm shorter than the space between the lenses: only with 1.4 mm added do all three
  printed focal lengths come out and the image stay at one place. So A is taken as the distance to
  the stop, and the stop is 1.4 mm in front of the second group. The surface numbers here count the
  stop.
- The table was read by an AI from the text of the patent and traced before it was taken.
