# Zoom lens, 11 elements, 4.167 to 56.25 mm, f/1.45 to 1.7

- lens: US5940221A/example-6
- source: US5940221A
- example: Example 6, TABLE 16 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.167 to 56.25
- f_number: 1.45 to 1.7
- half_field_deg: 32.75 to 2.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co. Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.167 to 56.25
mm at f/1.45 to 1.7, with a half field of 32.75 to 2.65 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d14 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.167 | 2000 | 1.45 | 32.75 | 0.6 | 25.935 | 8.3053 | 2.0108 | 1.774322 |
| 2 | 25.475 | 2000 | 1.43 | 5.5 | 19.415 | 7.12 | 4.6678 | 5.6483 | 1.777528 |
| 3 | 56.25 | 2000 | 1.7 | 2.65 | 23.42 | 3.115 | 6.6035 | 3.7126 | 1.776258 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 57.356 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 29.666 | 9 | 1.60311 / 60.7 | element 2 |
| 3 | -325.613 | 0.25 | air |  |
| 4 | 27.006 | 5.25 | 1.6779 / 55.5 | element 3 |
| 5 | 84.223 | d5 | air |  |
| 6 | 84.223 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 7.324 | 4.25 | air |  |
| 8 | -11.842 | 1 | 1.66547 / 55.4 | element 5, asphere |
| 9 | 8.418 | 3.5 | 1.80518 / 25.5 | element 6 |
| 10 | 358.315 | d10 | air |  |
| 11 | 9.38 | 4.63 | 1.60602 / 57.8 | element 7, asphere |
| 12 | -12.936 | 0.88 | air | asphere |
| 13 | -27.143 | 0.88 | 1.80518 / 25.5 | element 8 |
| 14 | 23.067 | d14 | air |  |
| 15 | 17.011 | 4 | 1.60602 / 57.8 | element 9, asphere |
| 16 | -7.236 | 0.88 | 1.80518 / 25.5 | element 10 |
| 17 | -12.235 | d17 | air |  |
| 18 | infinity | 4 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -2.27425E-06 | 2.61039E-07 | -1.12618E-07 | 8.34883E-10 |
| 11 | 0 | -1.31558E-04 | -8.26093E-07 | 3.09874E-08 | -1.31465E-11 |
| 12 | 0 | 2.57561E-04 | -1.25429E-06 | 9.21017E-08 | -1.15056E-09 |
| 15 | 0 | -1.9324E-04 | -1.33396E-06 | 9.29033E-08 | -3.91206E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.167 | mm | 0.0167 | printed | Example 6, TABLE 16 in text.md |
| f_2 | focal length | position 2 | 25.475 | mm | 0.102 | printed | Example 6, TABLE 16 in text.md |
| f_3 | focal length | position 3 | 56.25 | mm | 0.225 | printed | Example 6, TABLE 16 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed space d10 (24.05, 5.235 and 1.23) is too small. 1.885 mm is added here at every
  position, a value that the patent does not print; probably the diaphragm in front of the third
  group was left out of the table. With this one number all three printed focal lengths follow and
  the image stays in one place.
- The spaces are printed for an object at 2 m, so the lens file has the object there. The focal
  lengths are those at this setting.
- Position 2 is the one where the fourth lens group comes closest to the third.
- The table was read by an AI from the text of the patent and traced before it was taken.
