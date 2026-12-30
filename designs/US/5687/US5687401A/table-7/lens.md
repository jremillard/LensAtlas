# Zoom lens, 8 elements, 39.145 to 130.957 mm, f/4 to 5.6

- lens: US5687401A/table-7
- source: US5687401A
- example: Table 7 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.145 to 130.957
- f_number: 4 to 5.6
- half_field_deg: 29.2 to 9.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "High variable-power ratio, high aperture ratio,
zoom optical system". It has 8 elements and 4 aspheric surfaces. The focal length is 39.145 to
130.957 mm at f/4 to 5.6, with a half field of 29.2 to 9.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 39.145 | 4 | 29.2 | 1.136 | 13.169 | 23.065 | 7 |
| 2 | 71.595 | 5 | 16.4 | 18.988 | 2.331 | 11.356 | 26 |
| 3 | 130.957 | 5.6 | 9.2 | 33.535 | 1.472 | 1.403 | 56.773 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.624 | 1.1 | 1.84083 / 28.51 | element 1 |
| 2 | 23.268 | 1.08 | air |  |
| 3 | 23.485 | 5 | 1.55021 / 63.89 | element 2 |
| 4 | 120.647 | d4 | air |  |
| 5 | 135.809 | 0.8 | 1.834 / 37.34 | element 3 |
| 6 | 14.218 | 0.173 | air |  |
| 7 | 14.413 | 3.592 | 1.80737 / 24.7 | element 4 |
| 8 | 43.397 | d8 | air |  |
| 9 | infinity | 4.934 | air | stop |
| 10 | -59.965 | 2.484 | 1.80047 / 26.01 | element 5, asphere |
| 11 | 39.943 | 0.1 | air | asphere |
| 12 | 46.659 | 7.02 | 1.64039 / 57.99 | element 6 |
| 13 | -13.079 | d13 | air | asphere |
| 14 | -73.476 | 3.682 | 1.84666 / 23.78 | element 7 |
| 15 | -30.766 | 2.582 | air | asphere |
| 16 | -18.124 | 1.5 | 1.74428 / 46.68 | element 8 |
| 17 | 128.895 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 60.216 | -2.559E-04 | 1.365E-06 | -2.83E-08 | 1.474E-10 |
| 11 | -63.083 | -6.491E-05 | 3.035E-08 | 3.669E-09 | -7.123E-11 |
| 13 | -0.037 | 9.061E-08 | 7.695E-08 | -3.14E-09 | 5.07E-11 |
| 15 | 2.644 | -3.587E-06 | 1.172E-08 | 4.297E-11 | 4.252E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.145 | mm | 0.157 | printed | Table 7 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 7 | mm | 0.23487 | printed | Table 7 in text.md |
| f_2 | focal length | position 2 | 71.595 | mm | 0.286 | printed | Table 7 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 26 | mm | 0.42957 | printed | Table 7 in text.md |
| f_3 | focal length | position 3 | 130.957 | mm | 0.524 | printed | Table 7 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 56.773 | mm | 0.785742 | printed | Table 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands directly at the end of the space in front of it, between the second and third
  group. The row S of the patent is surface 9 here, so later surfaces count one more.
- The radius of surface 14 of the patent (15 here) is printed as 30.766. Used here: -30.766, as in
  the other lenses of the patent. Then all focal lengths and back focuses follow to 4 digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
