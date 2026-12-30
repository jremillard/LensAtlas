# Lens of sapphire and perfluoromethyldecalin, 0.7 to 2.5 micrometers

- lens: US5491583A/table-9
- source: US5491583A
- example: Table 9, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere
- materials: crystal or quartz and liquid
- configurations: 1
- object: infinity
- wavelength_um: 1.0
- reading: AI

## Description

A small lens by Lockheed for red and near infrared light. A layer of perfluoromethyldecalin lies
between two thin lenses of sapphire. It works from 0.7 to 2.5 micrometers without focusing again.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 1.0 micrometer.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.711299 | 0.355981 | 1.755737 | Sapphire |
| 2 | 11.831142 | 0.253695 | 1.313807 | liquid, perfluoromethyldecalin |
| 3 | -5.238293 | 0.355981 | 1.755737 | Sapphire |
| 4 | -6.988988 | 25.41049 | air |  |

Materials are index at 1.0 micrometer.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | light from infinity | 25.4105 | mm | 0.127 | printed | Table 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4 here.
- The prescription table has the index of the d line. The lens is made for 1.0 micrometer, so the
  index at this wavelength was taken from the next table of the patent. It also has 0.7, 0.9, 1.5
  and 2.5 micrometers, see text.md.
- Focal length: not printed. The table gives 25.4 mm (1.000 inch) at 1.0 micrometer.
- The table was read by an AI from the text of the patent and traced before it was taken.
