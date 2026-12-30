# Camera lens, 8 elements, 1 mm, f/1.6

- lens: US3915558A/example-2
- source: US3915558A
- example: Example 2 in text.md
- type: camera lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.6
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 8 elements
with spherical surfaces only. The focal length is 1 mm at f/1.6, with a half field of 31 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.125 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.065 | 1.565 | element 1 |
| 2 | 1 | 0.3 | air |  |
| 3 | 1.4 | 0.08 | 1.508 | element 2 |
| 4 | 0.92 | 0.355 | air |  |
| 5 | 1.4 | 0.28 | 1.713 | element 3 |
| 6 | -1.92 | 0.015 | air |  |
| 7 | 0.81 | 0.24 | 1.713 | element 4 |
| 8 | 0.79 | 0.25 | air |  |
| 9 | -6 | 0.075 | 1.508 | element 5 |
| 10 | 1.5 | 0.11 | air |  |
| 11 | -1.5 | 0.035 | 1.847 | element 6 |
| 12 | 0.92 | 0.24 | 1.788 | element 7 |
| 13 | -0.92 | 0.001 | air |  |
| 14 | infinity | 0.104574 | 1.788 | element 8 |
| 15 | -1.66895 | 1 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 1 | mm | 0.003 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
