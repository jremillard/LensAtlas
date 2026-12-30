# Infrared camera lens, 200 mm F/0.7, 40 degrees

- lens: US4738496A/table-5
- source: US4738496A
- example: Table 5, in text.md
- type: infrared lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200.0
- f_number: 0.7
- half_field_deg: 20.0
- wavelength_um: 2.2
- reading: AI

## Description

A very bright and wide lens for infrared cameras at 2.2 micrometers, by Ludvik Canzek. Germanium,
silicon and quartz keep it short. A flat plate in front of the detector is part of the design. From
the patent "High speed infrared wide angle lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 2.2 micrometers. Abbe numbers are not printed.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 0.7 (focal length divided by entrance pupil diameter).
- Half field: 20 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 301.16 | 16 | 4.0875 | germanium |
| 2 | 436.75 | 26.7 | air |  |
| 3 | -2358.79 | 16 | 1.4350 | fused quartz |
| 4 | 210.08 | 126.8 | air |  |
| 5 | 244.25 | 16 | 4.0875 | germanium |
| 6 | 341.43 | 89.1 | air |  |
| 7 | 200 | 15 | 3.4462 | silicon |
| 8 | 247.8 | 23.6 | air |  |
| 9 | infinity | 12 | 1.4350 | cover plate of the detector, fused quartz |
| 10 | infinity | 5.803471 | air |  |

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
