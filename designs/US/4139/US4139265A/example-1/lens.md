# Camera lens, 6 elements, 100 mm, f/1.8

- lens: US4139265A/example-1
- source: US4139265A
- example: Example 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 23
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Nippon Kogaku K. K. from the patent "Modified gauss type photographic lens". It has
6 elements with spherical surfaces only. The focal length is 100 mm at f/1.8, with a half field of
23 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 12.694 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.457 | 8.915 | 1.79631 / 40.8 | element 1 |
| 2 | 383.527 | 0.194 | air |  |
| 3 | 41.473 | 9.109 | 1.78797 / 47.5 | element 2 |
| 4 | 63.178 | 1.938 | air |  |
| 5 | 98.837 | 2.132 | 1.74 / 28.2 | element 3 |
| 6 | 31.395 | 25.388 | air |  |
| 7 | -31.977 | 2.519 | 1.74 / 28.2 | element 4 |
| 8 | -193.798 | 10.465 | 1.74443 / 49.4 | element 5 |
| 9 | -40 | 0.194 | air |  |
| 10 | 395.93 | 6.686 | 1.79631 / 40.8 | element 6 |
| 11 | -96.225 | 72.9 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 72.9 | mm | 0.6 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
