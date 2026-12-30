# Compact zoom with a diffractive surface, 39.35 to 126.13 mm, example 2

- lens: US6154323A/example-2
- source: US6154323A
- example: Example 2, in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere, diffractive
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.35 to 126.13
- f_number: 3.6 to 11.54
- half_field_deg: 28.06 to 9.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for compact film cameras, by Olympus. It has a front group that gathers light and a rear
group that spreads it, and only the space between them changes. One surface carries a fine
diffractive pattern, whose color error has the opposite sign of that of glass, so that few elements
are enough.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The diffractive surface is written as in the patent: a layer without thickness that has the index
  1001 at the d line (587.6 nm) and an Abbe number of -3.45. At another wavelength its index minus 1
  grows in proportion to the wavelength.

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 |
|---|---|---|---|---|---|
| 1 | 39.35 | 3.6 | 28.06 | 16.81796 | 8.5 |
| 2 | 75.03 | 6.87 | 15.92 | 6.71325 | 40.53 |
| 3 | 126.13 | 11.54 | 9.7 | 2.2 | 86.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.23881 | 2.5 | 1.7495 / 35.28 | element 1, asphere |
| 2 | 11.99789 | 4.02698 | air | asphere |
| 3 | 67.87361 | 0 | 1001 / -3.45 | diffractive element, asphere |
| 4 | 67.87657 | 4.09637 | 1.51633 / 64.14 | element 2 |
| 5 | -12.29798 | 1.7 | air |  |
| 6 | infinity | d6 | air | stop |
| 7 | -73.232 | 3.2 | 1.58144 / 40.75 | element 3, asphere |
| 8 | -26.11312 | 4.23647 | air | asphere |
| 9 | -11.96875 | 1 | 1.72916 / 54.68 | element 4 |
| 10 | -103.16767 | d10 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.92522E-04 | -2.40451E-06 | 2.37816E-08 | -1.57985E-10 | 1.33926E-13 | 0 |
| 2 | 0 | -3.0841E-04 | -2.14845E-06 | 2.75231E-08 | 2.47003E-10 | -3.16403E-12 | 0 |
| 3 | -0.00632241 | -4.71686E-09 | 3.4281E-10 | -9.66991E-12 | 1.06266E-13 | 0 | 0 |
| 7 | 28.902 | 4.34134E-05 | 7.93558E-07 | -5.85701E-08 | 1.40223E-09 | -1.40884E-11 | 5.34936E-14 |
| 8 | 0 | -3.49699E-05 | 1.98882E-06 | -9.60916E-08 | 1.83104E-09 | -1.61211E-11 | 5.48017E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.35 | mm | 0.157 | printed | table |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 8.5 | mm | 0.157 | printed | table |
| f_2 | focal length | position 2 | 75.03 | mm | 0.3 | printed | table |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 40.53 | mm | 0.3 | printed | table |
| f_3 | focal length | position 3 | 126.13 | mm | 0.505 | printed | table |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 86.4 | mm | 0.505 | printed | table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the patent prints the exponent of the term A6 of surface 1 as 10^-5. 10^-6 is used, as
  in the similar examples. As printed no sharp picture comes about; with 10^-6 the path difference
  on the axis is a fraction of a wavelength.
- The power of the diffractive layer is 1000 times the small difference of the curvatures of its two
  sides. The last printed digit of these radii changes the focal length by some tenths of a percent,
  so small differences from the printed values are due to rounding.
- The table was read by an AI from the text of the patent and traced before it was taken.
