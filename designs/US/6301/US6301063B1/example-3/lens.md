# Scanner lens, 7 elements, 56.8 mm

- lens: US6301063B1/example-3
- source: US6301063B1
- example: Example 3, table 3, in text.md
- type: scanner lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 56.8
- wavelength_um: 0.5461
- reading: AI

## Description

A scanner lens by Fuji Photo Optical Co., Ltd. from the patent "Color image readout lens". It has 7
elements with spherical surfaces only. The focal length is 56.8 mm.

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
| 1 | 26.404 | 2.7 | 1.48915 / 70.1 | element 1 |
| 2 | 110.46 | 0.15 | air |  |
| 3 | 18.84 | 5.65 | 1.59447 / 68 | element 2 |
| 4 | -22.306 | 1.01 | 1.57392 / 52.7 | element 3 |
| 5 | 14.274 | 2.4 | air |  |
| 6 | infinity | 6.09 | air | stop |
| 7 | -12.236 | 1.01 | 1.57046 / 42.5 | element 4 |
| 8 | 39.496 | 5 | 1.6052 / 65.1 | element 5 |
| 9 | -18.927 | 0.33 | air |  |
| 10 | -547.1 | 3.5 | 1.70557 / 41 | element 6 |
| 11 | -21.842 | 3.93 | air |  |
| 12 | -18.975 | 2.4 | 1.61669 / 44 | element 7 |
| 13 | -44.946 | 32.67454 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 56.8 | mm | 0.19 | printed | Example 3, table 3, in text.md |
| f_lens2 | focal length of lens 2 alone in air | surfaces 3 and 4 | 18.12 | mm | 0.13 | printed | power 0.0552 below table 3 in text.md |
| f_lens5 | focal length of lens 5 alone in air | surfaces 8 and 9 | 21.83 | mm | 0.15 | printed | power 0.0458 below table 3 in text.md |
| f_lens7 | focal length of lens 7 alone in air | surfaces 12 and 13 | -55.25 | mm | 0.48 | printed | power -0.0181 below table 3 in text.md |
| f_lens3 | focal length of lens 3 alone in air | surfaces 4 and 5 | -15.02 | mm | 0.1 | printed | power -0.0666 below table 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the power 0.0176 of the whole lens, not the focal length. The focal length given
  here is one divided by it.
- The text puts the stop between the third and the fourth lens. That is the flat surface 6 of the
  table.
- The text gives the lenses of this patent an effective F-number of about 8 to 11 and magnifications
  from -0.6 to -1.7. The table is used here for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.
