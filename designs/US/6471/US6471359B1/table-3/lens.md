# Wide projection lens for a flat television, 12.172 mm, field 76.2 degrees

- lens: US6471359B1/table-3
- source: US6471359B1
- example: Table 3 (example 3), in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 12.172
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

- Object at a distance of 560 from surface 1.
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 3.48 mm
  for drawings.
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 185.85848 | 7.8 | 1.492000 / 57.1000 | asphere |
| 2 | 97.40266 | 4.6 | air | asphere |
| 3 | 405.91275 | 3.2 | 1.755199 / 27.5305 |  |
| 4 | 87.34872 | 21.727393 | 1.516798 / 64.1983 |  |
| 5 | -224.08248 | 6.693089 | air |  |
| 6 | 46.98371 | 2.6 | 1.744002 / 44.7200 |  |
| 7 | 18.29422 | 13.165295 | air |  |
| 8 | -28.05156 | 1.8 | 1.744002 / 44.7200 |  |
| 9 | 28.05156 | 10.6 | 1.603419 / 38.0106 |  |
| 10 | -78.48956 | 9.790251 | air |  |
| 11 | 105.5512 | 7.2 | 1.698944 / 30.0506 |  |
| 12 | -105.5512 | 52.831551 | air |  |
| 13 | infinity | 13.408848 | air | stop |
| 14 | -152.257 | 2.8 | 1.716998 / 47.9611 |  |
| 15 | 17.49745 | 9.494726 | 1.755199 / 27.5305 |  |
| 16 | -68.96429 | 4.537513 | air |  |
| 17 | 108.45527 | 8.647337 | 1.487489 / 70.4412 |  |
| 18 | -19.79304 | 2.2 | 1.755198 / 27.5305 |  |
| 19 | 33.97477 | 8.717297 | 1.487489 / 70.4412 |  |
| 20 | -60.44431 | 0.4 | air |  |
| 21 | 66.78502 | 9.401764 | 1.603110 / 60.6946 |  |
| 22 | -42.17616 | 14 | air |  |
| 23 | infinity | 1 | 1.516798 / 64.1983 | glass plate |
| 24 | infinity | 1.5 | air |  |
| 25 | infinity | 28.8 | 1.647689 / 33.8482 | prism that joins the colors |
| 26 | infinity | 25.9 | 1.846662 / 23.8256 | prism that joins the colors |
| 27 | infinity | 0.7 | 1.516798 / 64.1983 | glass plate |
| 28 | infinity | 2.484934 | air |  |
| 29 | infinity | 1.1 | 1.516798 / 64.1983 | front glass of the light valve |
| 30 | infinity | 0 | air | light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 3.300474 | 3.93322E-07 | -1.29511E-10 | -7.61463E-15 | -1.16965E-18 |
| 2 | -9.289157 | -5.59233E-07 | 8.98122E-11 | -1.72015E-14 | -1.67674E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.172 | mm | 0.037 | printed | text after Table 3 |
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.15 | printed | the table ends at the light valve |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 7: the patent prints the radius 13.29422. With 18.29422 the focal length is 12.178 mm
  (printed 12.172) and the image lies exactly on the light valve; with the printed number they are
  9.17 and 1.7 mm off. So the digit 3 is a misprint for 8.
- The patent does not print the F-number of the lens. It only says that such lenses need F/3.5 or
  brighter.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.5 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
