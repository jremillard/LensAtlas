# Tilt lens, 13 elements, 34.87 mm, f/2.68

- lens: US11977323B2/embodiment-6
- source: US11977323B2
- example: Numerical embodiment 6, in text.md
- type: tilt lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 34.87
- f_number: 2.68
- half_field_deg: 31.82
- wavelength_um: 0.5876
- reading: AI

## Description

A tilt lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 13 elements and two aspheric surfaces. The focal length is 34.87 mm at
f/2.68, with a half field of 31.82 degrees. It is a camera lens whose plane of focus can be tilted
by moving two lens groups sideways.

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
- Half field: 31.82 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 85.204 | 1.49 | 1.75305 / 52 | element 1 |
| 2 | 21.524 | 2.93 | air |  |
| 3 | -632.533 | 3.05 | 2.00137 / 27.8 | element 2 |
| 4 | -49.167 | 3.72 | air |  |
| 5 | -23.702 | 1.4 | 1.89114 / 20.3 | element 3 |
| 6 | -107.284 | 2.35 | air |  |
| 7 | 630.681 | 3.65 | 1.98981 / 29.9 | element 4 |
| 8 | -46.284 | 3.95 | air |  |
| 9 | infinity | 4.05 | air | stop |
| 10 | 140.52 | 3.89 | 1.49687 / 82 | element 5 |
| 11 | -37.137 | 1.84 | air |  |
| 12 | 45.522 | 4.23 | 1.97314 / 31 | element 6 |
| 13 | -493.733 | 2.44 | air |  |
| 14 | 52.744 | 1.85 | 1.60381 / 40.5 | element 7 |
| 15 | 18.661 | 4.61 | air |  |
| 16 | -19.108 | 1.86 | 1.81934 / 24.9 | element 8 |
| 17 | -250.571 | 0.25 | air |  |
| 18 | 39.902 | 5.96 | 1.50305 / 82.1 | element 9, asphere |
| 19 | -20.278 | 1.24 | 1.68616 / 30.8 | element 10 |
| 20 | -24.003 | 0.85 | air |  |
| 21 | -39.991 | 1.92 | 1.94168 / 33.1 | element 11, asphere |
| 22 | -26.925 | 1.36 | air |  |
| 23 | -35.312 | 3.17 | 1.50175 / 81.2 | element 12 |
| 24 | -25.878 | 11.32 | air |  |
| 25 | -19.673 | 1.87 | 1.51098 / 58.7 | element 13 |
| 26 | -34.236 | 16.48 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 18 | 0 | 6.09563E-06 | -6.67684E-08 | 5.30827E-10 | -1.28831E-12 |
| 21 | 0 | -1.35638E-05 | -2.09828E-08 | 5.63383E-11 | -6.19522E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 34.87 | mm | 0.139 | printed | numerical embodiment 6 in text.md |
| bf | paraxial focus from the last surface of the table |  | 16.48 | mm | 0.06 | printed | numerical embodiment 6 in text.md |
| fa | focal length of surfaces 7 to 8 |  | 43.68 | mm | 0.17 | printed | table 1 in text.md |
| fb | focal length of surfaces 12 to 13 |  | 43 | mm | 0.17 | printed | table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last row of the table has only the effective diameter, no distance. The last distance is the
  printed back focus, 16.48 mm; the printed total length fits.
- Real rays inside the printed effective diameters meet within 9.5 micrometers in the whole field.
- Tilt: two groups move sideways in opposite directions, group A (surfaces 7 to 8) by up to 3.54 mm
  and group B (surfaces 12 to 13) by up to 3.37 mm. That tilts the plane of focus and keeps the
  picture in place. The groups were found by their printed focal lengths, 43.68 and 43 mm. The table
  here is the centered state.
- The table was read by an AI from the text of the patent and traced before it was taken.
