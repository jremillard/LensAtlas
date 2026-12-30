# Magnifying endoscope objective, 9 elements, 1 to 1.2 mm

- lens: US8947785B2/example-3
- source: US8947785B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.2
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying endoscope objective by Fujifilm Corporation from the patent "Endoscope objective lens
and endoscope". It has 9 elements with spherical surfaces only. The focal length is 1 to 1.2 mm. One
lens group moves from the usual view to a magnified view of a near object. The patent scales the
lens to a focal length of 1 mm at the far object. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given. Use surface 10. No expected value depends on it.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d9 | d12 |
|---|---|---|---|---|
| 1 | 1 | 10.22 | 0.163 | 1.274 |
| 2 | 1.2 | 1.14 | 1.299 | 0.139 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.88 | 0.341 | 1.883 / 40.8 | element 1 |
| 2 | 1.121 | 0.431 | air |  |
| 3 | infinity | 0.227 | 1.699 / 30.1 | plane plate |
| 4 | infinity | 0.158 | air |  |
| 5 | -3.914 | 0.265 | 1.883 / 40.8 | element 2 |
| 6 | 1.189 | 0.732 | 1.5174 / 52.4 | element 3 |
| 7 | -2.517 | 1.228 | air |  |
| 8 | 2.972 | 0.46 | 1.497 / 81.5 | element 4 |
| 9 | -1.658 | d9 | air |  |
| 10 | 7.114 | 0.598 | 1.6727 / 32.1 | element 5 |
| 11 | -0.841 | 0.227 | 1.883 / 40.8 | element 6 |
| 12 | 5.944 | d12 | air |  |
| 13 | 2.381 | 0.782 | 1.5174 / 52.4 | element 7 |
| 14 | -2.607 | 0.076 | air |  |
| 15 | 12.178 | 0.853 | 1.4388 / 94.9 | element 8 |
| 16 | -1.303 | 0.303 | 1.9229 / 18.9 | element 9 |
| 17 | -3.35 | 0.648 | air |  |
| 18 | infinity | 2.422 | 1.5592 / 53.9 | plane plate |
| 19 | infinity | 0.227 | 1.5163 / 64.1 | plane plate |
| 20 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 1.2 | mm | 0.008 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table of this example does not say where the stop is. Surface 10 is taken because oblique rays
  through it meet on the image plane at the far object.
- The image lies on the back of the last glass plate.
- The focal length at the near object is from the condition ft/fw in the last table of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
