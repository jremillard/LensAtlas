# Endoscope objective, 5 elements, 1 mm

- lens: US8300325B2/example-3
- source: US8300325B2
- example: Example 3 (Third Example), in text.md
- type: endoscope objective
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Medical Systems Corp. from the patent "Objective lens and
endoscope using the same". It has 5 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 9.756 from surface 1.
- Stop: surface 5.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.527 | 1.768 / 72.23 | element 1 |
| 2 | 0.5824 | 0.427 | air |  |
| 3 | 1.6676 | 0.617 | 1.923 / 18.9 | element 2 |
| 4 | 2.5387 | 0.086 | air |  |
| 5 | infinity | 0.051 | air | stop |
| 6 | infinity | 0.812 | 1.729 / 54.68 | element 3 |
| 7 | -1.2546 | 0.051 | air |  |
| 8 | 2.0821 | 1.023 | 1.729 / 54.68 | element 4 |
| 9 | -1.0007 | 0.596 | 2.1 / 30 | element 5 |
| 10 | -3.3573 | 0.697 | air |  |
| 11 | infinity | 1.431 | 1.516 / 64.14 | plane plate |
| 12 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Table 1 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 9.756 mm | 0 | mm | 0.03 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The lens is scaled to a focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
