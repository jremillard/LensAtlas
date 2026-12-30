# Camera lens, 8 elements, 1 mm, f/2.8

- lens: US3833290A/example-8
- source: US3833290A
- example: Example 8 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 8 elements
with spherical surfaces only. The focal length is 1 mm at f/2.8, with a half field of 45 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0338 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.672 | 0.0341 | 1.713 / 53.85 | element 1 |
| 2 | 0.4559 | 0.3753 | air |  |
| 3 | 0.5378 | 0.2331 | 1.7283 / 28.68 | element 2 |
| 4 | 0.4003 | 0.0896 | air |  |
| 5 | 1.0129 | 0.191 | 1.78831 / 47.37 | element 3 |
| 6 | -0.4241 | 0.0377 | 1.65473 / 32.87 | element 4 |
| 7 | 2.251 | 0.0676 | air |  |
| 8 | 19.922 | 0.0493 | 1.4645 / 65.7 | element 5 |
| 9 | 0.612 | 0.444 | 1.66892 / 44.98 | element 6 |
| 10 | -0.4091 | 0.0372 | 1.84666 / 23.82 | element 7 |
| 11 | -0.653 | 0.4463 | air |  |
| 12 | -0.4724 | 0.0328 | 1.713 / 53.85 | element 8 |
| 13 | -0.9984 | 0.3207 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 8 in text.md |
| bf | paraxial focus from the last surface |  | 0.3207 | mm | 0.006 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that a diaphragm may stand in this space.
- The table was read by an AI from the text of the patent and traced before it was taken.
