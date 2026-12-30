# Zoom lens, 10 elements, 4.841 to 45.005 mm, f/1.46 to 2.72

- lens: US5978152A/example-5
- source: US5978152A
- example: TABLES 13 to 15 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.841 to 45.005
- f_number: 1.46 to 2.72
- half_field_deg: 29.91 to 3.26
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system". It has
10 elements and 4 aspheric surfaces. The focal length is 4.841 to 45.005 mm at f/1.46 to 2.72, with
a half field of 29.91 to 3.26 degrees. The table gives 3 positions.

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

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.841 | 2000 | 1.46 | 29.91 | 0.7 | 14.01 | 6.063 | 1.015 | 1.489464 |
| 2 | 23.311 | 2000 | 2.27 | 6.26 | 10.44 | 4.27 | 1.423 | 5.655 | 1.487687 |
| 3 | 45.005 | 2000 | 2.72 | 3.26 | 13.218 | 1.492 | 4.824 | 2.254 | 1.47847 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.914 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 18.815 | 4.38 | 1.60311 / 60.7 | element 2 |
| 3 | -62.375 | 0.2 | air |  |
| 4 | 14.3 | 2.5 | 1.6968 / 55.5 | element 3 |
| 5 | 33.778 | d5 | air |  |
| 6 | 33.778 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 4.871 | 2.38 | air |  |
| 8 | -6.1 | 0.8 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 7.007 | 1.68 | 1.80518 / 25.4 | element 6 |
| 10 | -53.117 | d10 | air |  |
| 11 | 9.271 | 4.26 | 1.66547 / 55.2 | element 7, asphere |
| 12 | -17.003 | 0.1 | air | asphere |
| 13 | 7.638 | 2.81 | 1.51633 / 64.1 | element 8 |
| 14 | 171.455 | 0.6 | 1.84666 / 23.9 | element 9 |
| 15 | 5.623 | d15 | air |  |
| 16 | 7.94 | 2.65 | 1.5145 / 63.1 | element 10, asphere |
| 17 | -35.233 | d17 | air |  |
| 18 | infinity | 4.3 | 1.51633 / 64.1 | filter and cover glass |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 1.19086 | 6.7636E-04 | 3.84156E-05 | -3.5863E-07 |
| 11 | -0.652397 | -9.97655E-05 | -3.13284E-07 | 0 |
| 12 | -7.30379 | -2.08333E-05 | -3.28248E-08 | 0 |
| 16 | 0.306179 | -2.43589E-04 | -9.73397E-06 | 1.33719E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.841 | mm | 0.0194 | printed | TABLES 13 to 15 in text.md |
| f_2 | focal length | position 2 | 23.311 | mm | 0.0932 | printed | TABLES 13 to 15 in text.md |
| f_3 | focal length | position 3 | 45.005 | mm | 0.18 | printed | TABLES 13 to 15 in text.md |
| fw_f1 | focal length of the whole lens in position 1 divided by that of lens group 1 (surfaces 1 to 5), without sign |  | 0.213 |  | 0.004 | printed | the conditional expressions after TABLE 15 |
| fw_f2 | focal length of the whole lens in position 1 divided by that of lens group 2 (surfaces 6 to 10), without sign |  | 1.082 |  | 0.006 | printed | the conditional expressions after TABLE 15 |
| fw_f3 | focal length of the whole lens in position 1 divided by that of lens group 3 (surfaces 11 to 15), without sign |  | 0.434 |  | 0.004 | printed | the conditional expressions after TABLE 15 |
| fw_f4 | focal length of the whole lens in position 1 divided by that of lens group 4 (surfaces 16 to 17), without sign |  | 0.376 |  | 0.004 | printed | the conditional expressions after TABLE 15 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not name it. Surface 1 would be useless for tracing the edge of the picture;
  with surface 11 the light passes and the picture is sharp.
- The index of surface 1 is printed as 1.50518 with the Abbe number 25.4. Used here: 1.80518, the
  catalog glass with this Abbe number. With it the focal length of the first group agrees with the
  printed ratio, and with 1.50518 it does not.
- The radius of surface 14 is printed as -171.455. Used here: 171.455. The focal lengths and the
  ratio fw/f3 then follow.
- The spaces are printed for an object at 2 m, so the lens file has the object there. The focal
  lengths are those of the lens at this setting.
- The table was read by an AI from the text of the patent and traced before it was taken.
