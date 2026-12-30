# Zoom lens, 9 elements, 29.028 to 82.132 mm, f/3.68 to 10.41

- lens: US5596453A/table-2
- source: US5596453A
- example: Table 2 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 29.028 to 82.132
- f_number: 3.68 to 10.41
- half_field_deg: 37.465 to 14.855
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Wide-angle zoom lens". It has 9
elements and 1 aspheric surface. The focal length is 29.028 to 82.132 mm at f/3.68 to 10.41, with a
half field of 37.465 to 14.855 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d12 | d18 |
|---|---|---|---|---|---|
| 1 | 29.028 | 3.68 | 37.465 | 10.31 | 8.51 |
| 2 | 82.132 | 10.41 | 14.855 | 2.5 | 60.08 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.426 | 2.3 | 1.56732 / 42.84 | element 1, asphere |
| 2 | 110.012 | 0.8 | air |  |
| 3 | -35.891 | 2.43 | 1.8042 / 46.5 | element 2 |
| 4 | 12.004 | 0.5 | air |  |
| 5 | 18.13 | 2.88 | 1.64769 / 33.84 | element 3 |
| 6 | -1494.739 | 0.38 | air |  |
| 7 | 25.296 | 5.5 | 1.497 / 81.61 | element 4 |
| 8 | -7.232 | 4.5 | 1.834 / 37.34 | element 5 |
| 9 | -13.676 | 0.36 | air |  |
| 10 | 237.843 | 1.92 | 1.5168 / 64.2 | element 6 |
| 11 | -17.445 | 1 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -49.256 | 2.47 | 1.72 / 43.9 | element 7 |
| 14 | -15.453 | 1.58 | air |  |
| 15 | -14.911 | 1.4 | 1.7725 / 49.62 | element 8 |
| 16 | -99.496 | 3.23 | air |  |
| 17 | -12.009 | 1.3 | 1.713 / 53.94 | element 9 |
| 18 | -48.744 | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.5460015507 | -1.580208730104E-06 | -4.780586170732E-07 | 1.425807030408E-08 | -1.622302301838E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.028 | mm | 0.116 | printed | Table 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 8.51 | mm | 0.174168 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 82.132 | mm | 0.329 | printed | Table 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 60.08 | mm | 0.492792 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The indexes of the lenses behind surfaces 10 and 15 are printed as 1.51580 and 1.72250. Used here:
  1.51680 and 1.77250, the glasses with Abbe numbers 64.20 and 49.62. Then the focal lengths and
  image distances fit within 0.02 %; as printed the focal lengths are 4 and 20 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
