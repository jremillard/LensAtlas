# Infrared camera lens, 200 mm F/1, 52 degrees

- lens: US4738496A/table-3
- source: US4738496A
- example: Table 3, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200.0
- f_number: 1.0
- half_field_deg: 26.0
- wavelength_um: 2.15
- reading: AI

## Description

A very bright and wide lens for infrared cameras at 2.15 micrometers, by Ludvik Canzek. Silicon and
quartz keep it short. A flat plate in front of the detector is part of the design. From the patent
"High speed infrared wide angle lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 2.15 micrometers. Abbe numbers are not printed.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1 (focal length divided by entrance pupil diameter).
- Half field: 26 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 240.54 | 14 | 3.4477 | silicon |
| 2 | 372.7 | 24.3 | air |  |
| 3 | -2632.24 | 13 | 1.4358 | fused quartz |
| 4 | 150.37 | 84.1 | air |  |
| 5 | 369.28 | 21 | 3.4477 | silicon |
| 6 | 775.86 | 100.9 | air |  |
| 7 | 260.93 | 15.5 | 3.4477 | silicon |
| 8 | 387.46 | 35.2 | air |  |
| 9 | infinity | 12.8 | 1.4358 | cover plate of the detector, fused quartz |
| 10 | infinity | 6.700139 | air |  |

Materials are the index only. The names of the materials are in the remarks.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The claims repeat the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
