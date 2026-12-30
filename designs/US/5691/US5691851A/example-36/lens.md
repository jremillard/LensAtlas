# Zoom lens, 9 elements, 28.84 to 101.42 mm, f/3.4 to 9

- lens: US5691851A/example-36
- source: US5691851A
- example: Example 36 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 28.84 to 101.42
- f_number: 3.4 to 9
- half_field_deg: 36.9 to 12.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 9 elements and 3 aspheric
surfaces. The focal length is 28.84 to 101.42 mm at f/3.4 to 9, with a half field of 36.9 to 12.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d11 | d13 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 28.84 | 3.4 | 36.9 | 9 | 1 | 2.78 | 14.06 | 7.471585 |
| 2 | 54.29 | not given | not given | 12.58 | 4.96 | 5.15 | 4.07 | 34.94536 |
| 3 | 101.42 | 9 | 12.05 | 0.8 | 6.42 | 5.81 | 0.75 | 70.29078 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.07 | 1.3 | 1.48749 / 70.2 | element 1 |
| 2 | 23.64 | 2.72 | air |  |
| 3 | 26.42 | 2.2 | 1.69895 / 30.1 | element 2 |
| 4 | 58.53 | d4 | air |  |
| 5 | 14.74 | 1 | 1.84666 / 23.8 | element 3 |
| 6 | 12.31 | 3.2 | 1.48749 / 70.2 | element 4 |
| 7 | -51.23 | d7 | air |  |
| 8 | infinity | 1.5 | air | stop |
| 9 | -21.12 | 1.5 | 1.6932 / 33.7 | element 5, asphere |
| 10 | -29.42 | 2 | 1.84666 / 23.8 | element 6 |
| 11 | -107.14 | d11 | air |  |
| 12 | -262.99 | 3.6 | 1.7725 / 49.6 | element 7 |
| 13 | -16.08 | d13 | air | asphere |
| 14 | -20.02 | 2.5 | 1.84666 / 23.8 | element 8, asphere |
| 15 | -15.59 | 0.27 | air |  |
| 16 | -15.13 | 2 | 1.7725 / 49.6 | element 9 |
| 17 | 375.01 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 9 | 4.986 | -3.292E-06 | 5.482E-07 |
| 13 | -3.21 | -7.421E-05 | 2.271E-07 |
| 14 | -0.7195 | -1.991E-06 | -5.659E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.84 | mm | 0.115 | printed | Example 36 in text.md |
| f_2 | focal length | position 2 | 54.29 | mm | 0.217 | printed | Example 36 in text.md |
| f_3 | focal length | position 3 | 101.42 | mm | 0.406 | printed | Example 36 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 10 is printed as 29.42; the minus sign is missing. With it all three focal
  lengths follow within 0.15 %.
- The space behind surface 13 is labeled D18 in the zoom table.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0076 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
