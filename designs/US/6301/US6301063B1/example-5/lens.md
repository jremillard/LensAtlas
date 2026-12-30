# Scanner lens, 7 elements, 57.1 mm

- lens: US6301063B1/example-5
- source: US6301063B1
- example: Example 5, table 5, in text.md
- type: scanner lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 57.1
- wavelength_um: 0.5461
- reading: AI

## Description

A scanner lens by Fuji Photo Optical Co., Ltd. from the patent "Color image readout lens". It has 7
elements with spherical surfaces only. The focal length is 57.1 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.27 | 2.8 | 1.58547 / 59.1 | element 1 |
| 2 | 179 | 2.5 | air |  |
| 3 | 21.552 | 5.61 | 1.57098 / 70.3 | element 2 |
| 4 | -21.329 | 1 | 1.54982 / 53.3 | element 3 |
| 5 | 16.807 | 2.4 | air |  |
| 6 | infinity | 5.88 | air | stop |
| 7 | -11.242 | 1 | 1.61669 / 44 | element 4 |
| 8 | 49.997 | 5.41 | 1.57098 / 70.9 | element 5 |
| 9 | -15.96 | 0.85 | air |  |
| 10 | 170.64 | 3.85 | 1.6734 / 47 | element 6 |
| 11 | -22.669 | 6.85 | air |  |
| 12 | -20.144 | 1.25 | 1.54344 / 46.9 | element 7 |
| 13 | -57.741 | 33.94254 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 57.1 | mm | 0.2 | printed | Example 5, table 5, in text.md |
| f_lens2 | focal length of lens 2 alone in air | surfaces 3 and 4 | 19.72 | mm | 0.14 | printed | power 0.0507 below table 5 in text.md |
| f_lens5 | focal length of lens 5 alone in air | surfaces 8 and 9 | 21.83 | mm | 0.15 | printed | power 0.0458 below table 5 in text.md |
| f_lens7 | focal length of lens 7 alone in air | surfaces 12 and 13 | -57.47 | mm | 0.51 | printed | power -0.0174 below table 5 in text.md |
| f_lens3 | focal length of lens 3 alone in air | surfaces 4 and 5 | -16.95 | mm | 0.12 | printed | power -0.059 below table 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the table prints the glass 1.61669 / 44.0 in the line of surface 6, the stop.
  It belongs to surface 7.
- The patent prints the power 0.0175 of the whole lens, not the focal length. The focal length given
  here is one divided by it.
- The text puts the stop between the third and the fourth lens. That is the flat surface 6 of the
  table.
- The text gives the lenses of this patent an effective F-number of about 8 to 11 and magnifications
  from -0.6 to -1.7. The table is used here for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.
