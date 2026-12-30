# Infrared lens of silicon with a liquid, 3 to 5 micrometers

- lens: US5687022A/table-v
- source: US5687022A
- example: Table V, in text.md
- type: infrared lens
- elements: 3
- surfaces: sphere
- materials: infrared material and liquid
- configurations: 1
- object: infinity
- wavelength_um: 4.0
- reading: AI

## Description

A small lens by Lockheed for infrared cameras. A layer of carbon tetrachloride, 0.05 mm thick, lies
between two thin lenses of silicon. It is much lighter than a lens without liquid.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 4.0 micrometers.

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.553333 | 0.508 | 3.422873 | silicon |
| 2 | 63.475133 | 0.0508 | 1.442761 | liquid 459487, carbon tetrachloride |
| 3 | 25.961365 | 0.508 | 3.422873 | silicon |
| 4 | 36.886083 | 24.90818 | air |  |

Materials are index at 4.0 micrometers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image | image distance from the last surface | light from infinity | 24.9082 | mm | 0.199 | printed | Table v |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All lengths are printed in inches and multiplied by 25.4 here.
- The index is given at 4 micrometers, the only one in this table. The patent also has the indexes
  at 3, 3.5, 4.5 and 6 micrometers, see text.md.
- The image distance 0.980637 inch is the same number as in Table I, to the last digit. It was
  probably copied. The table gives 0.9876.
- The table was read by an AI from the text of the patent and traced before it was taken.
