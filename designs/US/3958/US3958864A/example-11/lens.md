# Camera lens, 10 elements, 1 mm, f/2.1

- lens: US3958864A/example-11
- source: US3958864A
- example: Example 11 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.1
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 10 elements with spherical surfaces only. The focal length is 1 mm at f/2.1,
with a half field of 37 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.067262 behind surface 13, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.06896 | 0.274276 | 1.62299 / 58.06 | element 1 |
| 2 | 26.81329 | 0.116872 | air |  |
| 3 | 4.11457 | 0.103334 | 1.62299 / 58.06 | element 2 |
| 4 | 0.75189 | 0.406824 | air |  |
| 5 | -2.67095 | 0.527744 | 1.63854 / 55.38 | element 3 |
| 6 | -1.66321 | 0.001945 | air |  |
| 7 | 0.79976 | 0.109386 | 1.744 / 44.77 | element 4 |
| 8 | 0.61121 | 0.345903 | air |  |
| 9 | 0.99589 | 0.326579 | 1.744 / 44.77 | element 5 |
| 10 | -1.35427 | 0.100093 | 1.67003 / 47.12 | element 6 |
| 11 | 9.44666 | 0.076459 | air |  |
| 12 | -4.6844 | 0.165648 | 1.70181 / 41.02 | element 7 |
| 13 | -1.24868 | 0.134524 | air |  |
| 14 | -1.08993 | 0.047369 | 1.84666 / 23.82 | element 8 |
| 15 | 1.41522 | 0.071779 | air |  |
| 16 | -13.44784 | 0.107141 | 1.713 / 53.85 | element 9 |
| 17 | -0.92784 | 0.006631 | air |  |
| 18 | 3.60922 | 0.143634 | 1.78831 / 47.37 | element 10 |
| 19 | -2.87824 | 1.2621 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 11 in text.md |
| bf | paraxial focus from the last surface |  | 1.2621 | mm | 0.006 | printed | Example 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
