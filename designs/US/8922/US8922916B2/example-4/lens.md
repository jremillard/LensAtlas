# Magnifying endoscope objective, 9 elements, 1 to 1.47 mm

- lens: US8922916B2/example-4
- source: US8922916B2
- example: Example 4, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1 to 1.47
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

A magnifying endoscope objective by Fujifilm Corporation from the patent "Endoscope objective lens
and endoscope". It has 9 elements with spherical surfaces only. The focal length is 1 to 1.47 mm.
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
| 1 | 1 | 10.51 | 0.748 | 0.125 | 0.102 | 0.857 |
| 2 | 1.47 | 1.25 | 0.199 | 0.675 | 0.777 | 0.181 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.305 | 1.883 / 40.8 | element 1 |
| 2 | 0.915 | 0.378 | air |  |
| 3 | infinity | 0.203 | 1.7174 / 29.5 | plane plate |
| 4 | infinity | 0.383 | air |  |
| 5 | infinity | 0.237 | 1.883 / 40.8 | element 2 |
| 6 | 0.776 | 0.733 | 1.4388 / 94.9 | element 3 |
| 7 | -1.203 | d7 | air |  |
| 8 | 2.788 | 0.446 | 1.497 / 81.5 | element 4 |
| 9 | -1.256 | d9 | air |  |
| 10 | infinity | d10 | air | stop |
| 11 | infinity | 0.523 | 1.7552 / 27.5 | element 5 |
| 12 | -0.6 | 0.203 | 1.883 / 40.8 | element 6 |
| 13 | 2.604 | d13 | air |  |
| 14 | 1.413 | 0.722 | 1.5182 / 58.9 | element 7 |
| 15 | infinity | 0.257 | air |  |
| 16 | 2.778 | 0.881 | 1.4388 / 94.9 | element 8 |
| 17 | -0.968 | 0.271 | 1.9229 / 18.9 | element 9 |
| 18 | -2.404 | 0.837 | air |  |
| 19 | infinity | 2.169 | 1.5592 / 53.9 | plane plate |
| 20 | infinity | 0.203 | 1.5163 / 64.1 | plane plate |
| 21 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.008 | printed | Table 4 in text.md |
| f_2 | focal length | position 2 | 1.47 | mm | 0.008 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The focal length at the near object is from the condition ft/fw in the last table of the patent.
- The table was read by an AI from the text of the patent and traced before it was taken.
