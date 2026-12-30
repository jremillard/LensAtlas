# Camera lens, 11 elements, 1 mm, f/1.34

- lens: US4025169A/example-1
- source: US4025169A
- example: Example 1 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.34
- half_field_deg: 26
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/1.34, with a half
field of 26 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.31 | 0.146 | 1.639 | element 1 |
| 2 | 1.67 | 0.346 | air |  |
| 3 | 40 | 0.237 | 1.673 | element 2 |
| 4 | -4.535 | 0.2014 | air |  |
| 5 | 1.971 | 0.5338 | 1.744 | element 3 |
| 6 | 0.7735 | 0.8325 | air |  |
| 7 | -0.9192 | 0.6126 | 1.623 | element 4 |
| 8 | -1.35568 | 0.0685 | air |  |
| 9 | 4 | 0.26642 | 1.623 | element 5 |
| 10 | -4 | 0.00638 | air |  |
| 11 | 1.731 | 0.25246 | 1.658 | element 6 |
| 12 | 5.42638 | 0.33569 | air |  |
| 13 | 2.3605 | 0.14605 | 1.785 | element 7 |
| 14 | 1.183 | 0.21823 | air |  |
| 15 | 11.5687 | 0.09232 | 1.805 | element 8 |
| 16 | 1.4258 | 0.30382 | 1.488 | element 9 |
| 17 | -3.06946 | 0.00336 | air |  |
| 18 | 1.8595 | 0.19465 | 1.658 | element 10 |
| 19 | -12.0749 | 0.00336 | air |  |
| 20 | 4.10615 | 0.1628 | 1.623 | element 11 |
| 21 | -47.4162 | 1.4095 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 1.4095 | mm | 0.001 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.746.
- The last radius is printed as +47.4162. Used: -47.4162, as in example 2 and in the claim; with it
  the focal length and the image distance are exactly as printed (1.00000 and 1.4095).
- The table was read by an AI from the text of the patent and traced before it was taken.
