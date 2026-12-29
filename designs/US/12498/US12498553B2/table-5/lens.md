# Microscope tube lens, 4 elements, 200 mm

- lens: US12498553B2/table-5
- source: US12498553B2
- example: Table 5, TABLE-US-00005 in text.md
- type: microscope tube lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 200
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A microscope tube lens by NIKON CORPORATION from the patent "Microscope objective lens, microscope
optical system, and microscope device". It has 4 elements with spherical surfaces only. The focal
length is 200 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 75.043 | 5.1 | 1.6228 / 57.03 | element 1 |
| 2 | -75.043 | 2 | 1.7495 / 35.19 | element 2 |
| 3 | 1600.58 | 7.5 | air |  |
| 4 | 50.256 | 5.1 | 1.66755 / 41.96 | element 3 |
| 5 | -84.541 | 1.8 | 1.61266 / 44.4 | element 4 |
| 6 | 36.911 | 168.438 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 200 | mm | 0.8 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
