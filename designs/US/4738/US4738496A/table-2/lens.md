# Infrared camera lens, 200 mm F/1, 60 degrees

- lens: US4738496A/table-2
- source: US4738496A
- example: Table 2, in text.md
- type: infrared lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200.0
- f_number: 1.0
- half_field_deg: 30.0
- wavelength_um: 2.2
- reading: AI

## Description

A very bright and wide lens for infrared cameras at 2.2 micrometers, by Ludvik Canzek. Silicon and
quartz keep it short. A flat plate in front of the detector is part of the design. From the patent
"High speed infrared wide angle lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 2.2 micrometers. Abbe numbers are not printed.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1 (focal length divided by entrance pupil diameter).
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 318.62 | 15 | 3.4462 | silicon |
| 2 | 530.78 | 14 | air |  |
| 3 | -1092.26 | 13 | 1.4350 | fused quartz |
| 4 | 244.85 | 107.9 | air |  |
| 5 | 331.46 | 16.6 | 3.4462 | silicon |
| 6 | 606.32 | 103.5 | air |  |
| 7 | 223.68 | 15.4 | 3.4462 | silicon |
| 8 | 297.27 | 26.2 | air |  |
| 9 | -3030.85 | 14 | 1.4350 | fused quartz |
| 10 | 863.35 | 7.2 | air |  |
| 11 | infinity | 12.8 | 1.4350 | cover plate of the detector, fused quartz |
| 12 | infinity | 4.508803 | air |  |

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
