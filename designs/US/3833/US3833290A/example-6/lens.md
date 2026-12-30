# Camera lens, 8 elements, 1 mm, f/2.8

- lens: US3833290A/example-6
- source: US3833290A
- example: Example 6 in text.md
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
- Stop: 0.03255 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 45 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1296 | 0.0364 | 1.69761 / 38.56 | element 1 |
| 2 | 0.4729 | 0.259 | air |  |
| 3 | 0.7076 | 0.5023 | 1.80518 / 25.43 | element 2 |
| 4 | 0.4695 | 0.0364 | air |  |
| 5 | 0.6083 | 0.151 | 1.713 / 53.85 | element 3 |
| 6 | -0.4066 | 0.0221 | 1.57501 / 41.49 | element 4 |
| 7 | 2.3195 | 0.0651 | air |  |
| 8 | 2.5654 | 0.039 | 1.4645 / 65.7 | element 5 |
| 9 | 0.5082 | 0.5101 | 1.689 / 49.46 | element 6 |
| 10 | -0.3624 | 0.0299 | 1.85544 / 36.59 | element 7 |
| 11 | -0.723 | 0.337 | air |  |
| 12 | -0.4369 | 0.1028 | 1.62041 / 60.29 | element 8 |
| 13 | -1.4955 | 0.3109 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 6 in text.md |
| bf | paraxial focus from the last surface |  | 0.3109 | mm | 0.006 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that a diaphragm may stand in this space.
- The table was read by an AI from the text of the patent and traced before it was taken.
