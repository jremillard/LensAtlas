# Infrared camera lens, 100 mm F/1.1, 56 degrees

- lens: US4738496A/table-1
- source: US4738496A
- example: Table 1, in text.md
- type: infrared lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100.0
- f_number: 1.1
- half_field_deg: 28.0
- wavelength_um: 2.3254
- reading: AI

## Description

A very bright and wide lens for infrared cameras at 2.3254 micrometers, by Ludvik Canzek. Glass for
the infrared and quartz keep it short. A flat plate in front of the detector is part of the design.
From the patent "High speed infrared wide angle lens system".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 2.3254 micrometers. Abbe numbers are not printed.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 5. No expected value depends on it.
- F-number 1.1 (focal length divided by entrance pupil diameter).
- Half field: 28 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 106.07 | 12 | 1.7963 | IRG3 (Schott) |
| 2 | 313.83 | 9.1 | air |  |
| 3 | -289.43 | 7 | 1.4329 | fused quartz |
| 4 | 150.88 | 14.1 | air |  |
| 5 | -128.55 | 6.5 | 1.4329 | fused quartz |
| 6 | 130.71 | 9 | air |  |
| 7 | 1886.94 | 12 | 1.7963 | IRG3 (Schott) |
| 8 | -154.77 | 0.2 | air |  |
| 9 | 111.32 | 20 | 1.7963 | IRG3 (Schott) |
| 10 | infinity | 45.1 | air |  |
| 11 | 146.75 | 24 | 1.7963 | IRG3 (Schott) |
| 12 | -205.99 | 6.8 | air |  |
| 13 | -111.58 | 7.6 | 1.4329 | fused quartz |
| 14 | 199.37 | 14.7 | air |  |
| 15 | infinity | 6.4 | 1.4329 | cover plate of the detector, fused quartz |
| 16 | infinity | 6.379097 | air |  |

Materials are the index only. The names of the materials are in the remarks.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | head of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The claims repeat the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
