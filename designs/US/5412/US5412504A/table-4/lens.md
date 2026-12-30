# Objective of a disposable endoscope, seven plastic lenses

- lens: US5412504A/table-4
- source: US5412504A
- example: Table 4, in text.md
- type: endoscope objective
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.502
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle objective made only of molded plastic: two negative lenses in front, a meniscus, a
doublet, a thick meniscus and another doublet that sends the picture to the relays.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number as printed.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 6. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.1 | 1.492 / 57.4 | acrylic |
| 2 | 2.1 | 0.95 | air |  |
| 3 | infinity | 1 | 1.492 / 57.4 | acrylic |
| 4 | 2 | 1.0052 | air |  |
| 5 | -4.1706 | 2.5971 | 1.492 / 57.4 | acrylic |
| 6 | -2.6324 | 9.9876 | air |  |
| 7 | 16.0841 | 2.5 | 1.492 / 57.4 | acrylic |
| 8 | -2.8165 | 1 | 1.590 / 30.9 | polystyrene |
| 9 | -8.2942 | 0.5241 | air |  |
| 10 | 2.9956 | 2.4989 | 1.492 / 57.4 | acrylic |
| 11 | 2 | 9.935 | air |  |
| 12 | 8.1271 | 2.25 | 1.492 / 57.4 | acrylic |
| 13 | -5.2001 | 1 | 1.590 / 30.9 | polystyrene |
| 14 | -22.3952 | 4.0857 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| bf | image distance |  | 4.0857 | mm | 0.12 | printed | Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The object distance is left out in the table. For a far object the image is 4.003 behind the last
  surface, for an object 100 mm away 4.11; printed is 4.0857. The file uses the far object.
- The focal length is calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
