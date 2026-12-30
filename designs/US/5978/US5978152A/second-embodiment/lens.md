# Zoom lens, 10 elements, 4.886 to 44.946 mm, f/1.49 to 2.7

- lens: US5978152A/second-embodiment
- source: US5978152A
- example: TABLES 25 to 27 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 4.886 to 44.946
- f_number: 1.49 to 2.7
- half_field_deg: 29.615 to 3.265
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens system". It has
10 elements and 4 aspheric surfaces. The focal length is 4.886 to 44.946 mm at f/1.49 to 2.7, with a
half field of 29.615 to 3.265 degrees. The table gives 3 positions.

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

| position | focal length | object distance | F-number | half field (deg) | d5 | d10 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.886 | 2000 | 1.49 | 29.615 | 0.7 | 13.389 | 6.099 | 1 | 2.119084 |
| 2 | 23.143 | 2000 | 2.28 | 6.26 | 9.807 | 4.276 | 1.501 | 5.598 | 2.108318 |
| 3 | 44.946 | 2000 | 2.7 | 3.265 | 12.45 | 1.633 | 4.968 | 2.132 | 2.121456 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 48.298 | 0.9 | 1.80518 / 25.4 | element 1 |
| 2 | 17.769 | 4.53 | 1.60311 / 60.7 | element 2 |
| 3 | -67.792 | 0.2 | air |  |
| 4 | 14.615 | 2.67 | 1.6968 / 55.5 | element 3 |
| 5 | 42.519 | d5 | air |  |
| 6 | 42.519 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 4.84 | 2.15 | air |  |
| 8 | -6.475 | 0.8 | 1.66547 / 55.2 | element 5, asphere |
| 9 | 5.884 | 1.8 | 1.80518 / 25.4 | element 6 |
| 10 | -317.238 | d10 | air |  |
| 11 | 7.718 | 4.6 | 1.66547 / 55.2 | element 7, asphere |
| 12 | -12.767 | 0.1 | air | asphere |
| 13 | 15.123 | 2.4 | 1.51633 / 64.1 | element 8 |
| 14 | -37.47 | 0.1 | air |  |
| 15 | -47.282 | 0.6 | 1.84666 / 23.9 | element 9 |
| 16 | 6.34 | d16 | air |  |
| 17 | 8.043 | 2.5 | 1.5145 / 63.1 | element 10, asphere |
| 18 | -25.947 | d18 | air |  |
| 19 | infinity | 4 | 1.51633 / 64.1 | filter and cover glass |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 8 | -1.46313 | -6.71083E-04 | -2.14482E-05 |
| 11 | -0.754703 | -1.78353E-04 | 9.08433E-08 |
| 12 | -6.04953 | 2.71911E-06 | 8.94155E-08 |
| 17 | 0.292653 | -2.24651E-04 | -9.28589E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.886 | mm | 0.0195 | printed | TABLES 25 to 27 in text.md |
| f_2 | focal length | position 2 | 23.143 | mm | 0.0926 | printed | TABLES 25 to 27 in text.md |
| f_3 | focal length | position 3 | 44.946 | mm | 0.18 | printed | TABLES 25 to 27 in text.md |
| fw_f1 | focal length of the whole lens in position 1 divided by that of lens group 1 (surfaces 1 to 5), without sign |  | 0.225 |  | 0.004 | printed | the conditional expressions after TABLE 27 |
| fw_f2 | focal length of the whole lens in position 1 divided by that of lens group 2 (surfaces 6 to 10), without sign |  | 1.151 |  | 0.006 | printed | the conditional expressions after TABLE 27 |
| fw_f3 | focal length of the whole lens in position 1 divided by that of lens group 3 (surfaces 11 to 16), without sign |  | 0.441 |  | 0.004 | printed | the conditional expressions after TABLE 27 |
| fw_f4 | focal length of the whole lens in position 1 divided by that of lens group 4 (surfaces 17 to 18), without sign |  | 0.399 |  | 0.004 | printed | the conditional expressions after TABLE 27 |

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
