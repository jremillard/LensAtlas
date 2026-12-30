# Infrared camera lens, 100 mm F/0.7, 30 degrees

- lens: US4738496A/table-4
- source: US4738496A
- example: Table 4, in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 0.7
- half_field_deg: 15.0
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
- F-number 0.7 (focal length divided by entrance pupil diameter).
- Half field: 15 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.62 | 11.9 | 3.4477 | silicon |
| 2 | 266.72 | 9.3 | air |  |
| 3 | infinity | 5 | 1.4358 | fused quartz |
| 4 | 77.66 | 88.2 | air |  |
| 5 | 100.84 | 10.4 | 3.4477 | silicon |
| 6 | 142.54 | 34.8 | air |  |
| 7 | 151.52 | 7.4 | 3.4477 | silicon |
| 8 | 410.47 | 0.4 | air |  |
| 9 | 473.67 | 5 | 1.4358 | fused quartz |
| 10 | 113.31 | 6.3 | air |  |
| 11 | infinity | 5 | 1.4358 | cover plate of the detector, fused quartz |
| 12 | infinity | 5.114612 | air |  |

Materials are the index only. The names of the materials are in the remarks.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Table 4 prints d3 = 50. Claim 7 repeats the table with 5.0. With 50 the focal length is wrong,
  with 5.0 it is right.
- The claims repeat the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
