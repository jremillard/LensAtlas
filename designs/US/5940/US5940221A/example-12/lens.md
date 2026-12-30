# Zoom lens, 11 elements, 4.143 to 55.974 mm, f/1.47 to 1.78

- lens: US5940221A/example-12
- source: US5940221A
- example: Example 12, TABLE 34 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.143 to 55.974
- f_number: 1.47 to 1.78
- half_field_deg: 33.05 to 2.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co. Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.143 to
55.974 mm at f/1.47 to 1.78, with a half field of 33.05 to 2.6 degrees. The table gives 3 positions.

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

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d12 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.143 | 2000 | 1.47 | 33.05 | 0.6 | 24.2073 | 10.768 | 2.0097 | 5.286145 |
| 2 | 25.381 | 2000 | 1.48 | 5.65 | 18.163 | 6.6443 | 6.9534 | 5.8243 | 5.280833 |
| 3 | 55.974 | 2000 | 1.78 | 2.6 | 22 | 2.8073 | 9.1475 | 3.6302 | 5.275419 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.071 | 1.32 | 1.84666 / 23.9 | element 1 |
| 2 | 28.556 | 8.03 | 1.60311 / 60.7 | element 2 |
| 3 | -156.2 | 0.22 | air |  |
| 4 | 23.639 | 4.35 | 1.6779 / 55.5 | element 3 |
| 5 | 64.172 | d5 | air |  |
| 6 | 64.172 | 0.77 | 1.7725 / 49.6 | element 4 |
| 7 | 6.6 | 3.73 | air |  |
| 8 | -9.506 | 0.88 | 1.66547 / 55.4 | element 5, asphere |
| 9 | 8.8 | 2.86 | 1.80518 / 25.5 | element 6 |
| 10 | -94.27 | d10 | air |  |
| 11 | 13.417 | 2.97 | 1.5145 / 63.5 | element 7, asphere |
| 12 | -45.005 | d12 | air | asphere |
| 13 | 226.316 | 0.79 | 1.84666 / 23.9 | element 8 |
| 14 | 10.181 | 2.77 | 1.60602 / 57.8 | element 9 |
| 15 | -43.189 | 0.15 | air | asphere |
| 16 | 12.201 | 2.57 | 1.56883 / 56 | element 10 |
| 17 | -29.382 | d17 | air |  |
| 18 | infinity | 4 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.244209 | 6.83396E-05 | 2.20257E-06 | -3.21839E-07 | 7.74963E-09 |
| 11 | -0.0294965 | -7.49639E-05 | 1.79927E-07 | 2.17868E-08 | -8.97526E-10 |
| 12 | -70.6772 | -6.98136E-05 | 1.77128E-06 | -6.77553E-09 | -6.97157E-10 |
| 15 | 5.00685 | 8.69136E-05 | 3.994E-07 | 2.5831E-08 | -7.19329E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.143 | mm | 0.0166 | printed | Example 12, TABLE 34 in text.md |
| f_2 | focal length | position 2 | 25.381 | mm | 0.102 | printed | Example 12, TABLE 34 in text.md |
| f_3 | focal length | position 3 | 55.974 | mm | 0.224 | printed | Example 12, TABLE 34 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed space d10 (22.5473, 4.9843 and 1.1473) is too small. 1.66 mm is added here at every
  position, a value that the patent does not print; probably the diaphragm in front of the third
  group was left out of the table. With this one number all three printed focal lengths follow and
  the image stays in one place.
- The term A10 of surface 11 is printed as -8.97526E-09. Used here: -8.97526E-10. With the printed
  value the edge of the light misses the focus by 7 mm, with the other power of ten by less than 0.1
  mm.
- The spaces are printed for an object at 2 m, so the lens file has the object there. The focal
  lengths are those at this setting.
- Position 2 is the one where the fourth lens group comes closest to the third.
- The table was read by an AI from the text of the patent and traced before it was taken.
