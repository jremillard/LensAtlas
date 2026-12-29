# Wide projection lens for a flat television, 11.555 mm, field 79.6 degrees

- lens: US6471359B1/table-6
- source: US6471359B1
- example: Table 6 (example 6), in text.md
- type: projection lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 11.555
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
- Stop: surface 13.
- Aperture: not given in the text. No expected value depends on it. Use an entrance pupil of 3.3 mm
  for drawings.
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 73.54647 | 5 | 1.492000 / 57.1000 | asphere |
| 2 | 37.99018 | 17 | air | asphere |
| 3 | infinity | 6.665098 | air |  |
| 4 | 157.39258 | 5 | 1.755199 / 27.5305 |  |
| 5 | 32.58464 | 13 | air |  |
| 6 | -160 | 5 | 1.563839 / 60.8301 |  |
| 7 | 160 | 5 | air |  |
| 8 | -133.5341 | 13 | 1.603420 / 38.0299 |  |
| 9 | -29.38839 | 4 | 1.744002 / 44.7200 |  |
| 10 | -105.37172 | 11 | air |  |
| 11 | 451.49177 | 12 | 1.603420 / 38.0299 |  |
| 12 | -80.15704 | 150 | air |  |
| 13 | infinity | 26.066 | air | stop |
| 14 | 816.98841 | 3 | 1.716998 / 47.9611 |  |
| 15 | 24.30254 | 10 | 1.755199 / 27.5305 |  |
| 16 | -164.10964 | 8.813891 | air |  |
| 17 | 103.71281 | 10 | 1.487489 / 70.4412 |  |
| 18 | -29.27867 | 2.2 | 1.755198 / 27.5302 |  |
| 19 | 40.82757 | 8.486305 | 1.487489 / 70.4412 |  |
| 20 | -114.8373 | 0.1 | air |  |
| 21 | 67.53347 | 11 | 1.603110 / 60.6946 |  |
| 22 | -59.13659 | 15 | air |  |
| 23 | infinity | 1 | 1.516798 / 64.1983 | glass plate |
| 24 | infinity | 1.5 | air |  |
| 25 | infinity | 28.8 | 1.647689 / 33.8482 | prism that joins the colors |
| 26 | infinity | 25.9 | 1.846682 / 23.8256 | prism that joins the colors |
| 27 | infinity | 0.7 | 1.516798 / 64.1983 | glass plate |
| 28 | infinity | 5 | air |  |
| 29 | infinity | 1.1 | 1.516798 / 64.1983 | front glass of the light valve |
| 30 | infinity | 0 | air | light valve |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 1.708866 | -5.62408E-07 | 1.86508E-09 | -6.74529E-13 | 3.91593E-17 |
| 2 | -0.032907 | -1.77723E-06 | 1.36099E-09 | 1.9346E-12 | -1.94373E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 11.555 | mm | 0.035 | printed | text after Table 6 |
| image | paraxial image behind the last surface | object at the distance above | 0 | mm | 0.15 | printed | the table ends at the light valve |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the F-number of the lens. It only says that such lenses need F/3.5 or
  brighter.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
