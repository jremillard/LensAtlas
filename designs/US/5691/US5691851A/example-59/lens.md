# Zoom lens, 6 elements, 28.84 to 90.01 mm, f/3.46 to 9

- lens: US5691851A/example-59
- source: US5691851A
- example: Example 59 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 90.01
- f_number: 3.46 to 9
- half_field_deg: 36.9 to 13.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 6 elements and 6 aspheric
surfaces. The focal length is 28.84 to 90.01 mm at f/3.46 to 9, with a half field of 36.9 to 13.5
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d4 | d6 | d9 | d11 | d13 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.46 | 36.9 | 1.98 | 3.94 | 2.86 | 1.16 | 16.95 | 6.356893 |
| 2 | 51.85 | not given | not given | 2.66 | 9.24 | 6.21 | 3.33 | 5.44 | 36.89849 |
| 3 | 90.01 | 9 | 13.5 | 4.17 | 0.81 | 7.57 | 6.25 | 3.37 | 66.5377 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.83 | 1.3 | 1.49699 / 81.6 | element 1 |
| 2 | 249.68 | d2 | air | asphere |
| 3 | -691.61 | 1.6 | 1.49699 / 81.6 | element 2 |
| 4 | 54.33 | d4 | air | asphere |
| 5 | 13.16 | 2.5 | 1.51633 / 64.2 | element 3, asphere |
| 6 | -993.17 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | -19.61 | 2.5 | 1.80518 / 25.4 | element 4, asphere |
| 9 | -78.22 | d9 | air |  |
| 10 | -2685.7 | 4 | 1.77249 / 49.6 | element 5 |
| 11 | -15.54 | d11 | air | asphere |
| 12 | -14.51 | 1.8 | 1.63999 / 60.1 | element 6, asphere |
| 13 | -137.9 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.03345 | 6.074E-06 | -1.144E-08 | -1.574E-11 |
| 4 | 17.89 | -7.283E-06 | -4.857E-08 | -8.63E-11 |
| 5 | 0.1336 | 0 | 1.09E-07 | -2.087E-09 |
| 8 | 6.635 | -2.746E-06 | -3.565E-08 | 3.803E-08 |
| 11 | -0.9879 | -3.036E-05 | -2.304E-08 | -1.023E-09 |
| 12 | -0.285 | 7.882E-06 | -6.264E-08 | -4.413E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.116 | printed | Example 59 in text.md |
| f_2 | focal length | position 2 | 51.85 | mm | 0.209 | printed | Example 59 in text.md |
| f_3 | focal length | position 3 | 90.01 | mm | 0.362 | printed | Example 59 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- With the printed aspheric terms the picture is not sharp at the long end (0.2 mm wide on the axis, 0.4
  to 0.9 mm off it). A4 of surface 5 is printed as 0 without a power of ten, so a number may be lost
  there; it could not be found.
- The index of the second element is printed as "1.496.99"; it is 1.49699, as for the first element.
  The radius of surface 11 is printed as "-15 54", without its point.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.1 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
