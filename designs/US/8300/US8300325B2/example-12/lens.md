# Endoscope objective, 6 elements, 1 mm

- lens: US8300325B2/example-12
- source: US8300325B2
- example: Example 12 (Twelfth Example), in text.md
- type: endoscope objective
- elements: 6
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
endoscope using the same". It has 6 elements with spherical surfaces only. The focal length is 1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10.788 from surface 1.
- Stop: surface 5.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.473 | 1.768 / 72.23 | element 1 |
| 2 | 0.6646 | 0.547 | air |  |
| 3 | 4.2445 | 0.638 | 1.923 / 18.9 | element 2 |
| 4 | infinity | 0.057 | air |  |
| 5 | infinity | 0.057 | air | stop |
| 6 | infinity | 1.138 | 1.729 / 54.68 | element 3 |
| 7 | -1.4233 | 0.057 | air |  |
| 8 | 2.7121 | 1.138 | 1.729 / 54.68 | element 4 |
| 9 | -1.2341 | 0.733 | 2.317 / 22.4 | element 5 |
| 10 | -3.5304 | 0.778 | air |  |
| 11 | 7.5104 | 0.631 | 1.516 / 64.14 | element 6 |
| 12 | infinity | 0.852 | 1.516 / 64.14 | plane plate |
| 13 | infinity | 0 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.005 | printed | Table 1 in text.md |
| bf | paraxial image distance from the last surface of the table | object at 10.788 mm | 0 | mm | 0.03 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The image lies on the back of the last glass plate.
- The lens is scaled to a focal length of 1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
