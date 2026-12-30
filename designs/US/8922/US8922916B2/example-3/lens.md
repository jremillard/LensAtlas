# Magnifying endoscope objective, 9 elements, 1 to 1.58 mm

- lens: US8922916B2/example-3
- source: US8922916B2
- example: Example 3, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.58
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying endoscope objective by Fujifilm Corporation from the patent "Endoscope objective lens
and endoscope". It has 9 elements with spherical surfaces only. The focal length is 1 to 1.58 mm.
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
| 1 | 1 | 9.83 | 0.957 | 0.135 | 0.109 | 1.195 |
| 2 | 1.58 | 1.35 | 0.211 | 0.88 | 0.948 | 0.356 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.285 | 0.328 | 1.883 / 40.8 | element 1 |
| 2 | 0.821 | 0.469 | air |  |
| 3 | infinity | 0.219 | 1.6889 / 31.1 | plane plate |
| 4 | infinity | 0.157 | air |  |
| 5 | -8.811 | 0.255 | 1.9108 / 35.3 | element 2 |
| 6 | 0.855 | 0.885 | 1.4388 / 94.9 | element 3 |
| 7 | -1.102 | d7 | air |  |
| 8 | 3.929 | 0.483 | 1.4875 / 70.2 | element 4 |
| 9 | -1.343 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | infinity | 0.548 | 1.8052 / 25.4 | element 5 |
| 12 | -0.602 | 0.219 | 1.9108 / 35.3 | element 6 |
| 13 | 3.112 | d13 | air |  |
| 14 | 1.563 | 0.985 | 1.5182 / 58.9 | element 7 |
| 15 | -8.442 | 0.145 | air |  |
| 16 | 4.482 | 0.91 | 1.4388 / 94.9 | element 8 |
| 17 | -1.06 | 0.291 | 1.9229 / 18.9 | element 9 |
| 18 | -2.966 | 0.892 | air |  |
| 19 | infinity | 2.331 | 1.5592 / 53.9 | plane plate |
| 20 | infinity | 0.219 | 1.5163 / 64.1 | plane plate |
| 21 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | Table 3 in text.md |
| f_2 | focal length | position 2 | 1.58 | mm | 0.008 | printed | Table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The focal length at the near object is from the condition ft/fw in the last table of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
