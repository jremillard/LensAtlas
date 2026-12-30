# Zoom lens, 11 elements, 4.148 to 55.399 mm, f/1.47 to 1.87

- lens: US5940221A/example-1
- source: US5940221A
- example: Example 1, TABLE 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.148 to 55.399
- f_number: 1.47 to 1.87
- half_field_deg: 32.85 to 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co. Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.148 to
55.399 mm at f/1.47 to 1.87, with a half field of 32.85 to 2.6 degrees. The table gives 3 positions.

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
| 1 | 4.148 | 2000 | 1.47 | 32.85 | 0.7 | 20.53 | 6.8579 | 1.9339 | 2.558601 |
| 2 | 26.577 | 2000 | 1.7 | 5.3 | 15.411 | 5.819 | 2.6329 | 6.1589 | 2.552553 |
| 3 | 55.399 | 2000 | 1.87 | 2.6 | 18.7254 | 2.5046 | 5.2998 | 3.492 | 2.548926 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.971 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 24.189 | 7.3 | 1.62041 / 60.3 | element 2 |
| 3 | -262 | 0.2 | air |  |
| 4 | 21.621 | 4.3 | 1.6968 / 55.6 | element 3 |
| 5 | 64.086 | d5 | air |  |
| 6 | 65.769 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 5.836 | 3.35 | air |  |
| 8 | -9.174 | 0.8 | 1.66547 / 55.4 | element 5, asphere |
| 9 | 7.072 | 2.5 | 1.80518 / 25.5 | element 6 |
| 10 | infinity | d10 | air |  |
| 11 | 8.801 | 4.3 | 1.66547 / 63.5 | element 7, asphere |
| 12 | -20.369 | 1 | air | asphere |
| 13 | 29.59 | 0.8 | 1.84666 / 23.9 | element 8 |
| 14 | 8.73 | d14 | air |  |
| 15 | 11.44 | 4.3 | 1.60602 / 57.8 | element 9, asphere |
| 16 | -8.13 | 0.8 | 1.80518 / 25.5 | element 10 |
| 17 | -16.2 | d17 | air |  |
| 18 | infinity | 4 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | 2.67714E-05 | 1.10176E-06 | -4.88865E-07 | 7.01752E-09 |
| 11 | 0 | -2.08517E-04 | -1.47207E-06 | 2.74551E-08 | -7.22693E-10 |
| 12 | 0 | 1.60091E-04 | -2.12074E-06 | 7.70408E-08 | -1.18345E-09 |
| 15 | 0 | -1.11041E-04 | -1.71137E-06 | 4.77328E-08 | -1.05368E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.148 | mm | 0.0166 | printed | Example 1, TABLE 1 in text.md |
| f_2 | focal length | position 2 | 26.577 | mm | 0.106 | printed | Example 1, TABLE 1 in text.md |
| f_3 | focal length | position 3 | 55.399 | mm | 0.222 | printed | Example 1, TABLE 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed space d10 (19.02, 4.309 and 0.9946) is too small. 1.51 mm is added here at every
  position, a value that the patent does not print; probably the diaphragm in front of the third
  group was left out of the table. With this one number all three printed focal lengths follow and
  the image stays in one place.
- The spaces are printed for an object at 2 m, so the lens file has the object there. The focal
  lengths are those at this setting.
- Position 2 is the one where the fourth lens group comes closest to the third.
- The table was read by an AI from the text of the patent and traced before it was taken.
