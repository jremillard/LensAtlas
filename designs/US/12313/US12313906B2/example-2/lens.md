# Endoscope objective, 5 elements, 1 mm

- lens: US12313906B2/example-2
- source: US12313906B2
- example: Example 2, in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

An endoscope objective by OLYMPUS CORPORATION from the patent "Objective optical system, image
pickup apparatus,and endoscope". It has 5 elements with spherical surfaces only. The focal length is
1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5282 | 1.882997 / 40.76 | element 1 |
| 2 | 1.4384 | 0.8099 | air |  |
| 3 | -1.7653 | 0.8803 | 1.717362 / 29.52 | element 2 |
| 4 | -1.8357 | 0.9507 | air |  |
| 5 | infinity | 3.1691 | 1.882997 / 40.76 |  |
| 6 | infinity | 0.3873 | air | stop |
| 7 | 4.2554 | 1.2324 | 1.48749 / 70.23 | element 3 |
| 8 | -3.4103 | 0.2289 | air |  |
| 9 | infinity | 0.5282 | 1.49557 / 75 |  |
| 10 | infinity | 0.2289 | air |  |
| 11 | 3.199 | 1.5845 | 1.51633 / 64.14 | element 4 |
| 12 | -1.5388 | 0.5282 | 1.92286 / 18.9 | element 5 |
| 13 | -2.9349 | 0.8965 | air |  |
| 14 | infinity | 0.581 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.8803 | 1.507 / 63.26 |  |
| 16 | infinity | 0.0088 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The Abbe number of surface 15 and surface 16 are lost in this table ("1.507 17"). Examples 1, 3
  and 4 print 63.26 for the same material, and a last space of 0.0089, 0.0089 and 0.0085.
