# Camera lens, 9 elements, 1 mm, f/1.75

- lens: US3915558A/example-1
- source: US3915558A
- example: Example 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.75
- half_field_deg: 30.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 9 elements
with spherical surfaces only. The focal length is 1 mm at f/1.75, with a half field of 30.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.12 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6 | 0.081 | 1.62 | element 1 |
| 2 | 10 | 0.029 | air |  |
| 3 | 36 | 0.045 | 1.57 | element 2 |
| 4 | 0.92 | 0.32 | air |  |
| 5 | 1.4 | 0.08 | 1.508 | element 3 |
| 6 | 0.92 | 0.358 | air |  |
| 7 | 1.4 | 0.282 | 1.713 | element 4 |
| 8 | -1.96 | 0.01 | air |  |
| 9 | 0.8 | 0.24 | 1.713 | element 5 |
| 10 | 0.8 | 0.24 | air |  |
| 11 | -6 | 0.075 | 1.508 | element 6 |
| 12 | 1.5 | 0.11 | air |  |
| 13 | -1.5 | 0.035 | 1.847 | element 7 |
| 14 | 0.92 | 0.24 | 1.788 | element 8 |
| 15 | -0.92 | 0.001 | air |  |
| 16 | -36 | 0.095 | 1.788 | element 9 |
| 17 | -1.65985 | 0.9931 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 0.9931 | mm | 0.003 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent names this space as the place of the diaphragm.
- The table was read by an AI from the text of the patent and traced before it was taken.
