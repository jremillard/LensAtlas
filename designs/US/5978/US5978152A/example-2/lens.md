# Zoom lens, 10 elements, 4.9 to 45.1 mm, f/1.48 to 2.71

- lens: US5978152A/example-2
- source: US5978152A
- example: TABLES 4 to 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.9 to 45.1
- f_number: 1.48 to 2.71
- half_field_deg: 29.565 to 3.26
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system". It has
10 elements and 4 aspheric surfaces. The focal length is 4.9 to 45.1 mm at f/1.48 to 2.71, with a
half field of 29.565 to 3.26 degrees. The table gives 3 positions.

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
| 1 | 4.9 | 2000 | 1.48 | 29.565 | 0.7 | 13.383 | 6.099 | 1 | 1.735448 |
| 2 | 23.287 | 2000 | 2.3 | 6.245 | 9.807 | 4.276 | 1.468 | 5.631 | 1.721387 |
| 3 | 45.1 | 2000 | 2.71 | 3.26 | 12.45 | 1.633 | 4.958 | 2.141 | 1.731518 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.297 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 17.773 | 4.53 | 1.60311 / 60.7 | element 2 |
| 3 | -67.81 | 0.2 | air |  |
| 4 | 14.614 | 2.67 | 1.6968 / 55.5 | element 3 |
| 5 | 42.51 | d5 | air |  |
| 6 | 42.51 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 4.872 | 2.15 | air |  |
| 8 | -6.344 | 0.8 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 6.163 | 1.8 | 1.80518 / 25.4 | element 6 |
| 10 | -187.168 | d10 | air |  |
| 11 | 7.284 | 4.6 | 1.66547 / 55.2 | element 7, asphere |
| 12 | -10.816 | 0.1 | air | asphere |
| 13 | 26.909 | 2.4 | 1.51633 / 64.1 | element 8 |
| 14 | -60.749 | 0.6 | 1.84666 / 23.9 | element 9 |
| 15 | 6.45 | d15 | air |  |
| 16 | 7.829 | 2.85 | 1.5145 / 63.1 | element 10, asphere |
| 17 | -28.035 | d17 | air |  |
| 18 | infinity | 4.3 | 1.51633 / 64.1 | filter and cover glass |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -1.59927 | -7.38884E-04 | -2.01243E-05 |
| 11 | -0.664273 | -2.13723E-04 | -1.52307E-07 |
| 12 | -5.49224 | 2.18903E-05 | -1.59533E-08 |
| 16 | 0.28355 | -1.89844E-04 | -1.24516E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.9 | mm | 0.0196 | printed | TABLES 4 to 6 in text.md |
| f_2 | focal length | position 2 | 23.287 | mm | 0.0931 | printed | TABLES 4 to 6 in text.md |
| f_3 | focal length | position 3 | 45.1 | mm | 0.18 | printed | TABLES 4 to 6 in text.md |
| fw_f1 | focal length of the whole lens in position 1 divided by that of lens group 1 (surfaces 1 to 5), without sign |  | 0.226 |  | 0.004 | printed | the conditional expressions after TABLE 6 |
| fw_f2 | focal length of the whole lens in position 1 divided by that of lens group 2 (surfaces 6 to 10), without sign |  | 1.155 |  | 0.006 | printed | the conditional expressions after TABLE 6 |
| fw_f3 | focal length of the whole lens in position 1 divided by that of lens group 3 (surfaces 11 to 15), without sign |  | 0.442 |  | 0.004 | printed | the conditional expressions after TABLE 6 |
| fw_f4 | focal length of the whole lens in position 1 divided by that of lens group 4 (surfaces 16 to 17), without sign |  | 0.401 |  | 0.004 | printed | the conditional expressions after TABLE 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent does not name it. Surface 1 would be useless for tracing the edge of the picture;
  with surface 11 the light passes and the picture is sharp.
- The index of surface 1 is printed as 1.50518 with the Abbe number 25.4. Used here: 1.80518, the
  catalog glass with this Abbe number. With it the focal length of the first group agrees with the
  printed ratio, and with 1.50518 it does not.
- The spaces are printed for an object at 2 m, so the lens file has the object there. The focal
  lengths are those of the lens at this setting.
- The table was read by an AI from the text of the patent and traced before it was taken.
