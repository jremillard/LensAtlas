# Camera lens, 11 elements, 1 mm, f/1.29

- lens: US4025169A/example-4
- source: US4025169A
- example: Example 4 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.29
- half_field_deg: 26.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/1.29, with a half
field of 26.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.30888 | 0.146023 | 1.63854 / 55.38 | element 1 |
| 2 | 1.67033 | 0.345755 | air |  |
| 3 | 39.89615 | 0.236994 | 1.6727 / 32.2 | element 2 |
| 4 | -4.54148 | 0.201411 | air |  |
| 5 | 1.97097 | 0.533739 | 1.744 / 44.77 | element 3 |
| 6 | 0.77345 | 0.832498 | air |  |
| 7 | -0.91924 | 0.612625 | 1.62299 / 58.06 | element 4 |
| 8 | -1.35576 | 0.068815 | air |  |
| 9 | 3.8211 | 0.281975 | 1.62299 / 58.06 | element 5 |
| 10 | -3.60727 | 0.003357 | air |  |
| 11 | 1.73153 | 0.238336 | 1.65844 / 50.88 | element 6 |
| 12 | 4.47636 | 0.335685 | air |  |
| 13 | 2.35943 | 0.146023 | 1.7847 / 26.08 | element 7 |
| 14 | 1.18252 | 0.218195 | air |  |
| 15 | 11.57274 | 0.092313 | 1.80518 / 25.43 | element 8 |
| 16 | 1.42579 | 0.302116 | 1.48749 / 70.45 | element 9 |
| 17 | -3.05708 | 0.003357 | air |  |
| 18 | 1.86073 | 0.194697 | 1.65844 / 50.88 | element 10 |
| 19 | -12.08331 | 0.003357 | air |  |
| 20 | 4.1061 | 0.162807 | 1.62299 / 58.06 | element 11 |
| 21 | -47.41549 | 1.4095 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 4 in text.md |
| bf | paraxial focus from the last surface |  | 1.4095 | mm | 0.001 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.775.
- The table was read by an AI from the text of the patent and traced before it was taken.
