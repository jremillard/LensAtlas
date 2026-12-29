# Wide projection lens for a flat television, 11.499 mm, field 80 degrees

- lens: US6471359B1/table-1
- source: US6471359B1
- example: Table 1 (example 1), in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.499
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

- Object at a distance of 540 from surface 1.
- Stop: surface 12.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 3.29 mm
  for drawings.
- Half field: 40 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.70784 | 5 | 1.492000 / 57.1000 | asphere |
| 2 | 37.29446 | 23.7 | air | asphere |
| 3 | 125.68927 | 5 | 1.755199 / 27.5305 |  |
| 4 | 31.48412 | 12.421938 | air |  |
| 5 | -160 | 5 | 1.563839 / 60.8301 |  |
| 6 | 160 | 6.519286 | air |  |
| 7 | -61.01801 | 13 | 1.603420 / 38.0299 |  |
| 8 | -29.34008 | 4 | 1.744002 / 44.7200 |  |
| 9 | -63.37559 | 11 | air |  |
| 10 | 364.63158 | 12.384505 | 1.603420 / 38.0299 |  |
| 11 | -98.4377 | 129.631359 | air |  |
| 12 | infinity | 19.1 | air | stop |
| 13 | 850 | 3 | 1.716998 / 47.9611 |  |
| 14 | 23.92095 | 10 | 1.755199 / 27.5305 |  |
| 15 | -179.78647 | 8.8 | air |  |
| 16 | 126.51535 | 13 | 1.487489 / 70.4412 |  |
| 17 | -28.07726 | 2.2 | 1.755198 / 27.5302 |  |
| 18 | 42.15786 | 11 | 1.487489 / 70.4412 |  |
| 19 | -73.89607 | 1 | air |  |
| 20 | 71.45247 | 11 | 1.603110 / 60.6946 |  |
| 21 | -61.40521 | 15 | air |  |
| 22 | infinity | 1 | 1.516798 / 64.1983 | glass plate |
| 23 | infinity | 1.5 | air |  |
| 24 | infinity | 28.8 | 1.647689 / 33.8482 | prism that joins the colors |
| 25 | infinity | 25.9 | 1.846662 / 23.8256 | prism that joins the colors |
| 26 | infinity | 0.7 | 1.516798 / 64.1983 | glass plate |
| 27 | infinity | 5 | air |  |
| 28 | infinity | 1.1 | 1.516798 / 64.1985 | front glass of the light valve |
| 29 | infinity | 0 | air | light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 2.218449 | 9.3441E-07 | 1.25542E-09 | -9.54133E-13 | 2.1207E-16 |
| 2 | 0.053179 | -8.4925E-07 | 3.63847E-09 | -2.16156E-12 | -2.96822E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.499 | mm | 0.034 | printed | text after Table 1 |
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.15 | printed | the table ends at the light valve |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number of the lens. It only says that such lenses need F/3.5 or
  brighter.
- The three light valves (red, green, blue) stand at slightly different distances behind the prism,
  a few hundredths of a mm; the table has the middle one.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
