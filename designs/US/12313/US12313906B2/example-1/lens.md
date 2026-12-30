# Endoscope objective, 5 elements

- lens: US12313906B2/example-1
- source: US12313906B2
- example: Example 1, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: not given
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: AI

## Description

An endoscope objective by Olympus Corporation from the patent "Objective optical system, image
pickup apparatus,and endoscope". It has 5 elements with spherical surfaces only.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: surface 6.
- F-number: not given. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.5344 | 1.883 / 40.76 | element 1 |
| 2 | 1.4832 | 0.8194 | air |  |
| 3 | -1.6201 | 1.3944 | 1.71736 / 29.52 | element 2 |
| 4 | -1.7841 | 0.8372 | air |  |
| 5 | infinity | 3.2062 | 1.883 / 40.76 | prism, unfolded |
| 6 | infinity | 0.3919 | air | stop |
| 7 | 7.4745 | 1.2468 | 1.48749 / 70.23 | element 3 |
| 8 | -2.5512 | 0.2316 | air |  |
| 9 | infinity | 0.5344 | 1.49557 / 75 | plane plate |
| 10 | infinity | 0.2316 | air |  |
| 11 | 4.2858 | 1.6031 | 1.51633 / 64.14 | element 4 |
| 12 | -1.7117 | 0.5344 | 1.92286 / 18.9 | element 5 |
| 13 | -3.0991 | 0.7089 | air |  |
| 14 | infinity | 0.5878 | 1.51633 / 64.14 | plane plate |
| 15 | infinity | 0.8906 | 1.507 / 63.26 | plane plate |
| 16 | infinity | 0.0089 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| ratio_1 | focal length of element 2 divided by the focal length of the lens |  | 9.49 |  | 0.24 | printed | table of the conditional expressions in text.md |
| ratio_2 | focal length of element 1 divided by the focal length of surfaces 1 to 5 |  | 0.41 |  | 0.006 | printed | table of the conditional expressions in text.md |
| ratio_4 | focal length of surfaces 7 to 13 divided by the focal length of the lens |  | 2.95 |  | 0.035 | printed | table of the conditional expressions in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints no focal length, F-number, field or object distance. 1.011 mm follows from the
  table; the drawing data look scaled to a focal length of 1.
- Behind the front group stands a prism that turns the view to the side (surfaces 5 and 6). It is
  unfolded here.
- The table was read by an AI from the text of the patent and traced before it was taken.
