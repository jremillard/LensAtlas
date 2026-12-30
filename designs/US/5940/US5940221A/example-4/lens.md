# Zoom lens, 11 elements, 4.146 to 56.015 mm, f/1.46 to 1.89

- lens: US5940221A/example-4
- source: US5940221A
- example: Example 4, TABLE 10 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.146 to 56.015
- f_number: 1.46 to 1.89
- half_field_deg: 32.75 to 2.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co. Ltd. from the patent "Zoom lens and video camera
comprising the same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.146 to
56.015 mm at f/1.46 to 1.89, with a half field of 32.75 to 2.5 degrees. The table gives 3 positions.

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
| 1 | 4.146 | 2000 | 1.46 | 32.75 | 0.7 | 20.525 | 6.6027 | 2.0092 | 4.809845 |
| 2 | 26.945 | 2000 | 1.78 | 5.2 | 15.415 | 5.81 | 2.3611 | 6.2506 | 4.824392 |
| 3 | 56.015 | 2000 | 1.89 | 2.5 | 18.717 | 2.508 | 5.0594 | 3.5524 | 4.804428 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.927 | 1.2 | 1.84666 / 23.9 | element 1 |
| 2 | 23.81 | 7.2 | 1.60311 / 60.7 | element 2 |
| 3 | -258.414 | 0.2 | air |  |
| 4 | 21.623 | 4.2 | 1.6779 / 55.5 | element 3 |
| 5 | 67.283 | d5 | air |  |
| 6 | 67.283 | 0.8 | 1.7725 / 49.6 | element 4 |
| 7 | 5.86 | 3.4 | air |  |
| 8 | -9.477 | 0.8 | 1.66547 / 55.4 | element 5, asphere |
| 9 | 6.763 | 2.8 | 1.80518 / 25.5 | element 6 |
| 10 | 291.397 | d10 | air |  |
| 11 | 9.754 | 4.6 | 1.60602 / 57.8 | element 7, asphere |
| 12 | -13.403 | 0.65 | air | asphere |
| 13 | -25.81 | 0.8 | 1.80518 / 25.5 | element 8 |
| 14 | 25.81 | d14 | air |  |
| 15 | 17.895 | 3.8 | 1.60602 / 57.8 | element 9, asphere |
| 16 | -8 | 0.8 | 1.80518 / 25.5 | element 10 |
| 17 | -13 | d17 | air |  |
| 18 | infinity | 4 | 1.51633 / 64.1 | element 11 |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0 | -3.58204E-06 | 4.90455E-07 | -3.25453E-07 | -3.18054E-09 |
| 11 | 0 | -1.20901E-04 | -5.56104E-07 | 2.86555E-08 | -8.21303E-10 |
| 12 | 0 | 2.27026E-04 | -8.78416E-07 | 4.07997E-08 | -9.77749E-10 |
| 15 | 0 | -1.68009E-04 | -1.13387E-06 | 2.53391E-08 | -8.39088E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.146 | mm | 0.0166 | printed | Example 4, TABLE 10 in text.md |
| f_2 | focal length | position 2 | 26.945 | mm | 0.108 | printed | Example 4, TABLE 10 in text.md |
| f_3 | focal length | position 3 | 56.015 | mm | 0.224 | printed | Example 4, TABLE 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 13 is printed as 25.81. Used here: -25.81. With the minus sign the focal
  length of the third group is 18.84 as printed, and all printed focal lengths follow.
- The printed space d10 (19.02, 4.305 and 1.003) is too small. 1.505 mm is added here at every
  position, a value that the patent does not print; probably the diaphragm in front of the third
  group was left out of the table. With this one number all three printed focal lengths follow and
  the image stays in one place.
- The spaces are printed for an object at 2 m, so the lens file has the object there. The focal
  lengths are those at this setting.
- Position 2 is the one where the fourth lens group comes closest to the third.
- The table was read by an AI from the text of the patent and traced before it was taken.
