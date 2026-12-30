# Endoscope objective, 5 elements, 1 mm

- lens: US8300325B2/example-4
- source: US8300325B2
- example: Example 4 (Fourth Example), in text.md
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

- Object at a distance of 7.466 from surface 1.
- Stop: surface 5.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.35 | 1.768 / 72.23 | element 1 |
| 2 | 0.6203 | 0.502 | air |  |
| 3 | 5.2669 | 0.989 | 1.762 / 26.52 | element 2 |
| 4 | infinity | 0.035 | air |  |
| 5 | infinity | 0.035 | air | stop |
| 6 | infinity | 1.031 | 1.729 / 54.68 | element 3 |
| 7 | -1.3807 | 0.115 | air |  |
| 8 | 2.1475 | 1.166 | 1.729 / 54.68 | element 4 |
| 9 | -1.4072 | 1.03 | 2.317 / 22.4 | element 5 |
| 10 | -6.4805 | 0.581 | air |  |
| 11 | infinity | 1.596 | 1.516 / 64.14 | plane plate |
| 12 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Table 1 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 7.466 mm | 0 | mm | 0.03 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The lens is scaled to a focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
