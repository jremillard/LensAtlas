# Wide projection lens for a flat television, 14.99 mm, field 66 degrees

- lens: US6471359B1/table-2
- source: US6471359B1
- example: Table 2 (example 2), in text.md
- type: projection lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 14.99
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens for a projection television that is as flat as possible, by Samsung. A retrofocus
lens of two widely spaced groups: a mirror between them folds the light. The front lens is of
plastic and aspheric, the rear group has a cemented triplet. A long prism for joining three colors
fits behind it, and the light meets the light valve at right angles over the whole field
(telecentric). The table runs from the screen to the light valve.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 450 from surface 1.
- Stop: surface 11.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 4.28 mm
  for drawings.
- Half field: 33 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.11788 | 3.8 | 1.492000 / 57.1000 | asphere |
| 2 | 27.04569 | 11.13842 | air | asphere |
| 3 | 98.74432 | 2.6 | 1.589128 / 61.2526 |  |
| 4 | 25.77401 | 9.930264 | air |  |
| 5 | -31.29662 | 2.8 | 1.755199 / 27.5305 |  |
| 6 | 67.49116 | 4.282723 | air |  |
| 7 | 220.74214 | 8.773917 | 1.603419 / 38.0106 |  |
| 8 | -44.24024 | 0.2 | air |  |
| 9 | 112.26585 | 9.423619 | 1.581439 / 40.8907 |  |
| 10 | -55.00218 | 61.353965 | air |  |
| 11 | infinity | 10.715968 | air | stop |
| 12 | -127.00206 | 2.8 | 1.716998 / 47.9611 |  |
| 13 | 19.19043 | 8.979675 | 1.755199 / 27.5305 |  |
| 14 | -66.44009 | 7.543979 | air |  |
| 15 | 183.11477 | 7.792129 | 1.487489 / 70.4412 |  |
| 16 | -21.06304 | 2.2 | 1.755198 / 27.5302 |  |
| 17 | 38.99451 | 8.486305 | 1.487489 / 70.4412 |  |
| 18 | -44.24024 | 0.2 | air |  |
| 19 | 55.00218 | 8.598881 | 1.603110 / 60.6946 |  |
| 20 | -55.00218 | 5 | air |  |
| 21 | infinity | 1 | 1.516798 / 64.1983 | glass plate |
| 22 | infinity | 1.5 | air |  |
| 23 | infinity | 1 | 1.516798 / 64.1983 | glass plate |
| 24 | infinity | 1.5 | 1.550000 / 50.0000 |  |
| 25 | infinity | 55.2 | 1.846662 / 23.8256 | prism that joins the colors |
| 26 | infinity | 0.7 | 1.516798 / 64.1983 | glass plate |
| 27 | infinity | 2.5 | air |  |
| 28 | infinity | 1.1 | 1.516798 / 64.1983 | front glass of the light valve |
| 29 | infinity | 0 | air | light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 4.962903 | 9.226E-06 | -2.2374E-09 |
| 2 | -1.10154 | 1.42531E-05 | 1.7211E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14.99 | mm | 0.045 | printed | text after Table 2 |
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.15 | printed | the table ends at the light valve |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number of the lens. It only says that such lenses need F/3.5 or
  brighter.
- The three light valves (red, green, blue) stand at slightly different distances behind the prism,
  a few hundredths of a mm; the table has the middle one.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
