# Camera lens, 12 elements, 1 mm, f/3.5

- lens: US3864026A/example-5
- source: US3864026A
- example: Example 5 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 55
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "Wide angle photographic lens". It has 12
elements with spherical surfaces only. The focal length is 1 mm at f/3.5, with a half field of 55
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.053 behind surface 19, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.472 | 0.205 | 1.623 / 58.1 | element 1 |
| 2 | 1.778 | 0.932 | air |  |
| 3 | 4.039 | 0.139 | 1.691 / 54.7 | element 2 |
| 4 | 1.804 | 0.656 | air |  |
| 5 | 10.15 | 0.342 | 1.785 / 26.1 | element 3 |
| 6 | -9.043 | 0.008 | air |  |
| 7 | 2.859 | 0.168 | 1.713 / 53.9 | element 4 |
| 8 | 1.277 | 0.457 | air |  |
| 9 | 2.423 | 0.915 | 1.713 / 53.9 | element 5 |
| 10 | -1.324 | 0.223 | 1.564 / 43.8 | element 6 |
| 11 | -3.813 | 0.004 | air |  |
| 12 | 1.74 | 0.048 | 1.788 / 47.4 | element 7 |
| 13 | 0.501 | 0.223 | air |  |
| 14 | 1.715 | 0.368 | 1.785 / 26.1 | element 8 |
| 15 | -8.66 | 0.049 | air |  |
| 16 | infinity | 0.053 | 1.522 / 59.5 | filter |
| 17 | infinity | 0.047 | air |  |
| 18 | -58.72 | 0.177 | 1.465 / 65.7 | element 9 |
| 19 | -0.713 | 0.106 | air |  |
| 20 | -1.551 | 0.51 | 1.785 / 26.1 | element 10 |
| 21 | 2.304 | 0.079 | air |  |
| 22 | -2.604 | 0.165 | 1.465 / 65.7 | element 11 |
| 23 | -0.824 | 0.004 | air |  |
| 24 | 13.34 | 0.182 | 1.465 / 65.7 | element 12 |
| 25 | -1.443 | 2.357 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 2.357 | mm | 0.009 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
