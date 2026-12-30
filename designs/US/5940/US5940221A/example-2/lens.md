# Zoom lens, 11 elements, 4.161 to 55.932 mm, f/1.47 to 1.61

- lens: US5940221A/example-2
- source: US5940221A
- example: Example 2, TABLE 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.161 to 55.932
- f_number: 1.47 to 1.61
- half_field_deg: 32.85 to 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co. Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.161 to
55.932 mm at f/1.47 to 1.61, with a half field of 32.85 to 2.6 degrees. The table gives 3 positions.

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
| 1 | 4.161 | 2000 | 1.47 | 32.85 | 0.5 | 23.908 | 7.9542 | 2.0108 | 0.4024561 |
| 2 | 25.528 | 2000 | 1.44 | 5.7 | 17.811 | 6.597 | 4.0352 | 5.9298 | 0.4004306 |
| 3 | 55.932 | 2000 | 1.61 | 2.6 | 21.56 | 2.848 | 6.2289 | 3.7361 | 0.3945828 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.317 | 1.38 | 1.84666 / 23.9 | element 1 |
| 2 | 27.817 | 8.28 | 1.62041 / 60.3 | element 2 |
| 3 | -301.3 | 0.23 | air |  |
| 4 | 24.864 | 4.95 | 1.6968 / 55.6 | element 3 |
| 5 | 73.699 | d5 | air |  |
| 6 | 75.634 | 0.92 | 1.7725 / 49.6 | element 4 |
| 7 | 6.711 | 3.85 | air |  |
| 8 | -10.55 | 0.92 | 1.66547 / 55.4 | element 5, asphere |
| 9 | 8.133 | 2.88 | 1.80518 / 25.5 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | 8.685 | 4.26 | 1.66547 / 63.5 | element 7, asphere |
| 12 | -19.013 | 1.15 | air | asphere |
| 13 | 27.094 | 0.92 | 1.84666 / 23.9 | element 8 |
| 14 | 8.272 | d14 | air |  |
| 15 | 11.192 | 4.37 | 1.60602 / 57.8 | element 9, asphere |
| 16 | -7.92 | 0.92 | 1.80518 / 25.5 | element 10 |
| 17 | -15.79 | d17 | air |  |
| 18 | infinity | 4 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 1.76026E-05 | 5.47769E-07 | -1.83782E-07 | 1.99482E-09 |
| 11 | 0 | -2.21404E-04 | -1.72418E-06 | 2.75784E-08 | -6.79334E-10 |
| 12 | 0 | 1.71017E-04 | -2.36394E-06 | 8.95789E-08 | -1.35203E-09 |
| 15 | 0 | -1.18887E-04 | -1.91761E-06 | 5.59757E-08 | -1.29318E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.161 | mm | 0.0166 | printed | Example 2, TABLE 4 in text.md |
| f_2 | focal length | position 2 | 25.528 | mm | 0.102 | printed | Example 2, TABLE 4 in text.md |
| f_3 | focal length | position 3 | 55.932 | mm | 0.224 | printed | Example 2, TABLE 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed space d10 (22.178, 4.867 and 1.118) is too small. 1.73 mm is added here at every
  position, a value that the patent does not print; probably the diaphragm in front of the third
  group was left out of the table. With this one number all three printed focal lengths follow and
  the image stays in one place.
- The spaces are printed for an object at 2 m, so the lens file has the object there. The focal
  lengths are those at this setting.
- Position 2 is the one where the fourth lens group comes closest to the third.
- The table was read by an AI from the text of the patent and traced before it was taken.
