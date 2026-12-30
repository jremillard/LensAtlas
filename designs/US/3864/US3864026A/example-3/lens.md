# Camera lens, 13 elements, 1 mm, f/3.5

- lens: US3864026A/example-3
- source: US3864026A
- example: Example 3 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "Wide angle photographic lens". It has 13
elements with spherical surfaces only. The focal length is 1 mm at f/3.5, with a half field of 50
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.056 behind surface 21, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.713 | 0.16 | 1.623 / 58.1 | element 1 |
| 2 | 1.794 | 0.948 | air |  |
| 3 | 22.89 | 0.345 | 1.623 / 58.1 | element 2 |
| 4 | -18.05 | 0.006 | air |  |
| 5 | 4.793 | 0.13 | 1.691 / 54.7 | element 3 |
| 6 | 1.822 | 0.545 | air |  |
| 7 | 11.46 | 0.321 | 1.785 / 26.1 | element 4 |
| 8 | -14.25 | 0.003 | air |  |
| 9 | 2.823 | 0.123 | 1.713 / 53.9 | element 5 |
| 10 | 1.378 | 0.462 | air |  |
| 11 | 2.172 | 0.922 | 1.713 / 53.9 | element 6 |
| 12 | -1.586 | 0.215 | 1.564 / 43.8 | element 7 |
| 13 | -3.06 | 0.003 | air |  |
| 14 | 1.675 | 0.051 | 1.788 / 47.4 | element 8 |
| 15 | 0.504 | 0.227 | air |  |
| 16 | 1.696 | 0.379 | 1.785 / 26.1 | element 9 |
| 17 | -7.29 | 0.056 | air |  |
| 18 | infinity | 0.052 | 1.522 / 59.5 | filter |
| 19 | infinity | 0.054 | air |  |
| 20 | -8.173 | 0.184 | 1.465 / 65.7 | element 10 |
| 21 | -0.707 | 0.112 | air |  |
| 22 | -1.383 | 0.513 | 1.785 / 26.1 | element 11 |
| 23 | 2.378 | 0.072 | air |  |
| 24 | -2.685 | 0.158 | 1.465 / 65.7 | element 12 |
| 25 | -0.835 | 0.004 | air |  |
| 26 | 22.61 | 0.178 | 1.465 / 65.7 | element 13 |
| 27 | -1.303 | 2.351 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 3 in text.md |
| bf | paraxial focus from the last surface |  | 2.351 | mm | 0.009 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
