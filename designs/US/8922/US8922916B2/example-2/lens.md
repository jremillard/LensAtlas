# Magnifying endoscope objective, 9 elements, 1 to 1.52 mm

- lens: US8922916B2/example-2
- source: US8922916B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.52
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying endoscope objective by Fujifilm Corporation from the patent "Endoscope objective lens
and endoscope". It has 9 elements with spherical surfaces only. The focal length is 1 to 1.52 mm.
One lens group moves from the usual view to a magnified view of a near object. The patent scales the
lens to a focal length of 1 mm at the far object. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 10.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

| position | focal length | object distance | d7 | d9 | d10 | d13 |
|---|---|---|---|---|---|---|
| 1 | 1 | 9.42 | 0.659 | 0.129 | 0.105 | 1.199 |
| 2 | 1.52 | 1.29 | 0.17 | 0.618 | 1.136 | 0.167 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.341 | 0.314 | 1.883 / 40.8 | element 1 |
| 2 | 0.864 | 0.505 | air |  |
| 3 | infinity | 0.209 | 1.699 / 30.1 | plane plate |
| 4 | infinity | 0.578 | air |  |
| 5 | infinity | 0.244 | 1.9037 / 31.3 | element 2 |
| 6 | 0.739 | 0.567 | 1.4388 / 94.9 | element 3 |
| 7 | -1.547 | d7 | air |  |
| 8 | 3.341 | 0.478 | 1.5481 / 45.8 | element 4 |
| 9 | -1.127 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | infinity | 0.53 | 1.699 / 30.1 | element 5 |
| 12 | -0.623 | 0.209 | 1.883 / 40.8 | element 6 |
| 13 | 4.895 | d13 | air |  |
| 14 | 1.699 | 0.735 | 1.4875 / 70.2 | element 7 |
| 15 | infinity | 0.149 | air |  |
| 16 | 2.578 | 0.924 | 1.4875 / 70.2 | element 8 |
| 17 | -1.28 | 0.279 | 1.9229 / 18.9 | element 9 |
| 18 | -4.759 | 0.876 | air |  |
| 19 | infinity | 2.232 | 1.5592 / 53.9 | plane plate |
| 20 | infinity | 0.209 | 1.5163 / 64.1 | plane plate |
| 21 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 1.52 | mm | 0.008 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The focal length at the near object is from the condition ft/fw in the last table of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
