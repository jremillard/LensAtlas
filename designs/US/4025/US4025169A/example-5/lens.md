# Camera lens, 11 elements, 1 mm, f/1.3

- lens: US4025169A/example-5
- source: US4025169A
- example: Example 5 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.3
- half_field_deg: 30.75
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 11 elements with spherical surfaces only. The focal length is 1 mm at f/1.3, with a half
field of 30.75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.25586 | 0.139391 | 1.62299 / 58.06 | element 1 |
| 2 | 1.69156 | 0.412113 | air |  |
| 3 | 5.78979 | 0.343428 | 1.6425 / 57.94 | element 2 |
| 4 | -5.87383 | 0.460597 | air |  |
| 5 | 1.99604 | 0.056565 | 1.744 / 44.77 | element 3 |
| 6 | 0.80039 | 0.569686 | air |  |
| 7 | -1.25941 | 0.428275 | 1.62004 / 36.37 | element 4 |
| 8 | -1.9255 | 0.149492 | air |  |
| 9 | 3.78696 | 0.175754 | 1.6425 / 57.94 | element 5 |
| 10 | 117.1978 | 0.218178 | air |  |
| 11 | 1.70381 | 0.298984 | 1.7847 / 26.08 | element 6 |
| 12 | -9.44427 | 0.391104 | air |  |
| 13 | -4.56597 | 0.076766 | 1.80518 / 25.43 | element 7 |
| 14 | 1.47541 | 0.183835 | air |  |
| 15 | -8.41722 | 0.064645 | 1.7847 / 26.08 | element 8 |
| 16 | 1.16357 | 0.410093 | 1.713 / 53.85 | element 9 |
| 17 | -2.47696 | 0.00404 | air |  |
| 18 | 3.84187 | 0.191916 | 1.6425 / 57.94 | element 10 |
| 19 | -3.95403 | 0.00404 | air |  |
| 20 | 1.96752 | 0.212117 | 1.56384 / 60.82 | element 11 |
| 21 | -7.94652 | 1.59591 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 1.59591 | mm | 0.001 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.769.
- The table was read by an AI from the text of the patent and traced before it was taken.
