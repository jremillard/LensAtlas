# Microscope tube lens, 2 elements, 195 mm

- lens: US12174359B2/table-4
- source: US12174359B2
- example: Table 4, TABLE-US-00004 in text.md
- type: microscope tube lens
- elements: 2
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 195
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5461
- reading: program

## Description

A microscope tube lens by Carl Zeiss CMP GmbH from the patent "Apochromatic microscope objective and
microscope". It has 2 elements with spherical surfaces only. The focal length is 195 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 175.3 | 7.4 | 1.4891 / 70.2 | element 1 |
| 2 | -70.29 | 2.6 | 1.658 / 39.5 | element 2 |
| 3 | -137.69 | 5 | air |  |
| 4 | infinity | 45 | 1.5187 / 64 |  |
| 5 | infinity | 157.34 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 195 | mm | 0.78 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
