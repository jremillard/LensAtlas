# Wide projection lens for a flat television, 11.195 mm, field 80.8 degrees

- lens: US6471359B1/table-5
- source: US6471359B1
- example: Table 5 (example 5), in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.195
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

- Object at a distance of 532.006748 from surface 1.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 3.2 mm
  for drawings.
- Half field: 40.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.06456 | 3.8 | 1.492000 / 57.1000 | asphere |
| 2 | 30.58247 | 11.144823 | air | asphere |
| 3 | 96.60368 | 12 | 1.566707 / 45.6381 |  |
| 4 | -75.09012 | 2 | 1.755198 / 27.5302 |  |
| 5 | -450.64453 | 1.266914 | air |  |
| 6 | 94.89034 | 2.6 | 1.744000 / 44.7000 |  |
| 7 | 17.75563 | 9.911742 | air |  |
| 8 | -38.83772 | 8.8 | 1.567334 / 43.4944 |  |
| 9 | -16.12728 | 2.6 | 1.744000 / 44.7000 |  |
| 10 | -163.58055 | 1.547785 | air |  |
| 11 | 160.09996 | 8.2 | 1.623261 / 40.8084 |  |
| 12 | -40.58371 | 58.504455 | air |  |
| 13 | infinity | 9.857715 | air | stop |
| 14 | 1629.64737 | 2.8 | 1.716998 / 47.9611 |  |
| 15 | 17.76734 | 8.655699 | 1.755199 / 27.5305 |  |
| 16 | -100.02345 | 10.993888 | air |  |
| 17 | 268.90957 | 7.47383 | 1.487489 / 70.4412 |  |
| 18 | -20.40146 | 2.2 | 1.755198 / 27.5302 |  |
| 19 | 37.06064 | 9.103066 | 1.487489 / 70.4412 |  |
| 20 | -46.75565 | 0.1 | air |  |
| 21 | 59.53424 | 8.740083 | 1.603110 / 60.6946 |  |
| 22 | -49.647 | 14 | air |  |
| 23 | infinity | 1 | 1.516798 / 64.1983 | glass plate |
| 24 | infinity | 1.5 | air |  |
| 25 | infinity | 27 | 1.647689 / 33.8482 | prism that joins the colors |
| 26 | infinity | 27 | 1.846662 / 23.8256 | prism that joins the colors |
| 27 | infinity | 0.7 | 1.516798 / 64.1983 | glass plate |
| 28 | infinity | 2.5 | air |  |
| 29 | infinity | 1.1 | 1.516798 / 64.1983 | front glass of the light valve |
| 30 | infinity | 0 | air | light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 2.906907 | 1.86893E-06 | -4.35502E-10 |
| 2 | -2.302706 | 7.35731E-06 | -7.23276E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.195 | mm | 0.034 | printed | text after Table 5 |
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.15 | printed | the table ends at the light valve |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number of the lens. It only says that such lenses need F/3.5 or
  brighter.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
