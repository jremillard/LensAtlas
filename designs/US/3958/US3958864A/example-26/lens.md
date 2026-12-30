# Camera lens, 9 elements, 1 mm, f/2.8

- lens: US3958864A/example-26
- source: US3958864A
- example: Example 26 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power photographic objective with large
angular field". It has 9 elements with spherical surfaces only. The focal length is 1 mm at f/2.8,
with a half field of 36.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.047321 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.67255 | 0.057943 | 1.60361 / 53.65 | element 1 |
| 2 | 0.67067 | 0.365043 | air |  |
| 3 | -1.64866 | 0.148721 | 1.62004 / 36.37 | element 2 |
| 4 | -1.32856 | 0.042492 | air |  |
| 5 | 2.13602 | 0.049252 | 1.744 / 44.77 | element 3 |
| 6 | 0.66107 | 0.303236 | air |  |
| 7 | 1.22743 | 0.083052 | 1.744 / 44.77 | element 4 |
| 8 | -66.53817 | 0.090778 | air |  |
| 9 | 1.03274 | 0.461615 | 1.6779 / 55.2 | element 5 |
| 10 | -1.23632 | 0.094641 | air |  |
| 11 | -0.80282 | 0.066635 | 1.48749 / 70.45 | element 6 |
| 12 | 0.99622 | 0.048286 | air |  |
| 13 | -8.26213 | 0.036697 | 1.80518 / 25.43 | element 7 |
| 14 | 0.66586 | 0.129407 | 1.51009 / 63.52 | element 8 |
| 15 | -0.75255 | 0.001931 | air |  |
| 16 | -32.41925 | 0.065669 | 1.6779 / 55.2 | element 9 |
| 17 | -1.42766 | 1.3481 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 26 in text.md |
| bf | paraxial focus from the last surface |  | 1.3481 | mm | 0.006 | printed | Example 26 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness d2 (surface 3) is printed as 1.48721. Used: 0.148721. With it the focal length is
  1.0000 and the image distance is the printed one.
- Stop: the patent says that this space may contain the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
