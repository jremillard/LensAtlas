# Wide projection lens for a flat television, 12.217 mm, field 79.7 degrees

- lens: US6471359B1/table-4
- source: US6471359B1
- example: Table 4 (example 4), in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.217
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

- Object at a distance of 550 from surface 1.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 3.49 mm
  for drawings.
- Half field: 39.85 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.12247 | 3.8 | 1.492000 / 57.1000 | asphere |
| 2 | 28.99368 | 12.425458 | air | asphere |
| 3 | 128.80707 | 2.8 | 1.747600 / 37.1023 |  |
| 4 | 30.1973 | 15.338375 | air |  |
| 5 | 93.37002 | 2.6 | 1.744000 / 44.7000 |  |
| 6 | 34.96475 | 13.233637 | air |  |
| 7 | -30.8413 | 2.8 | 1.572465 / 63.0503 |  |
| 8 | -59.98418 | 1.199447 | air |  |
| 9 | 2514.57747 | 5.073154 | 1.582526 / 41.0162 |  |
| 10 | -70.49557 | 0.294997 | air |  |
| 11 | -2391.23133 | 4.939323 | 1.673148 / 35.5359 |  |
| 12 | -71.08269 | 64 | air |  |
| 13 | infinity | 11.975729 | air | stop |
| 14 | -135.05089 | 2.8 | 1.716998 / 47.9611 |  |
| 15 | 20.27637 | 9.751138 | 1.755199 / 27.5305 |  |
| 16 | -64.39001 | 6.181027 | air |  |
| 17 | 266.53142 | 8.609736 | 1.487489 / 70.4412 |  |
| 18 | -21.03469 | 2.2 | 1.755198 / 27.5302 |  |
| 19 | 42.95067 | 8.702788 | 1.487489 / 70.4412 |  |
| 20 | -67.5945 | 0.1 | air |  |
| 21 | -1291.24473 | 4.176773 | 1.516798 / 64.1983 |  |
| 22 | -113.15583 | 0.1 | air |  |
| 23 | 89.76361 | 8.998417 | 1.578168 / 62.2996 |  |
| 24 | -47.79363 | 15 | air |  |
| 25 | infinity | 1 | 1.516798 / 64.1983 | glass plate |
| 26 | infinity | 1.5 | air |  |
| 27 | infinity | 31.3 | 1.647689 / 33.8482 | prism that joins the colors |
| 28 | infinity | 25.9 | 1.846662 / 23.8256 | prism that joins the colors |
| 29 | infinity | 0.7 | 1.516798 / 64.1983 | glass plate |
| 30 | infinity | 2.5 | air |  |
| 31 | infinity | 1.1 | 1.516798 / 64.1983 | front glass of the light valve |
| 32 | infinity | 0 | air | light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 1.573351 | 6.74899E-06 | -1.06946E-09 |
| 2 | -2.987658 | 1.95198E-05 | 4.28296E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.217 | mm | 0.037 | printed | text after Table 4 |
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.15 | printed | the table ends at the light valve |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number of the lens. It only says that such lenses need F/3.5 or
  brighter.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.5 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
