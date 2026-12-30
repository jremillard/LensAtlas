# Camera lens, 12 elements, 1 mm, f/1.33

- lens: US4025169A/example-3
- source: US4025169A
- example: Example 3 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.33
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl Zeiss-Stiftung from the patent "High speed wide angle objective lens system".
It has 12 elements with spherical surfaces only. The focal length is 1 mm at f/1.33, with a half
field of 30.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.25586 | 0.139391 | 1.62299 | element 1 |
| 2 | 1.69156 | 0.412113 | air |  |
| 3 | 5.78979 | 0.343428 | 1.6425 | element 2 |
| 4 | -5.87383 | 0.460597 | air |  |
| 5 | 1.99604 | 0.056565 | 1.744 | element 3 |
| 6 | 0.80039 | 0.569686 | air |  |
| 7 | -1.25941 | 0.428275 | 1.62004 | element 4 |
| 8 | -1.9255 | 0.149492 | air |  |
| 9 | 3.78696 | 0.16425 | 1.6425 | element 5 |
| 10 | infinity | 0.01 | air |  |
| 11 | 4.050827 | 0.17847 | 1.7847 | element 6 |
| 12 | infinity | 0.02 | air |  |
| 13 | 4.183696 | 0.624055 | 1.786 | element 7 |
| 14 | -4.183696 | 0.2679 | air |  |
| 15 | -4.050827 | 0.08 | 1.80518 | element 8 |
| 16 | 1.50027 | 0.249073 | air |  |
| 17 | -8.4172 | 0.0646458 | 1.7847 | element 9 |
| 18 | 1.16357 | 0.410093 | 1.713 | element 10 |
| 19 | -2.47696 | 0.00404 | air |  |
| 20 | 3.84187 | 0.191916 | 1.6425 | element 11 |
| 21 | -3.95403 | 0.00404 | air |  |
| 22 | 1.96752 | 0.212117 | 1.56384 | element 12 |
| 23 | -7.94652 | 1.5959 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 1.5959 | mm | 0.001 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1. The printed diameter of the entrance pupil is 0.752.
- The table was read by an AI from the text of the patent and traced before it was taken.
