# Lens of sapphire and hexane, 0.7 to 2.5 micrometers

- lens: US5491583A/table-5
- source: US5491583A
- example: Table 5, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere
- materials: crystal or quartz and liquid
- configurations: 1
- object: infinity
- wavelength_um: 1.0
- reading: AI

## Description

A small lens by Lockheed for red and near infrared light. A layer of hexane lies between two thin
lenses of sapphire. It works from 0.7 to 2.5 micrometers without focusing again.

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
| 1 | 121.529627 | 0.348539 | 1.755737 | Sapphire |
| 2 | -21.182813 | 0.120345 | 1.368913 | liquid 375580, hexane |
| 3 | -61.66452 | 0.348539 | 1.755737 | Sapphire |
| 4 | -35.457511 | 25.226391 | air |  |

Materials are index at 1.0 micrometer.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | light from infinity | 25.2264 | mm | 0.126 | printed | Table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4 here.
- The prescription table has the index of the d line. The lens is made for 1.0 micrometer, so the
  index at this wavelength was taken from the next table of the patent. It also has 0.7, 0.9, 1.5
  and 2.5 micrometers, see text.md.
- Focal length: not printed. The table gives 25.4 mm (1.000 inch) at 1.0 micrometer.
- The table was read by an AI from the text of the patent and traced before it was taken.
