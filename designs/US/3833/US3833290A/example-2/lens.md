# Camera lens, 9 elements, 1 mm, f/3.5

- lens: US3833290A/example-2
- source: US3833290A
- example: Example 2 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 3.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High power wide-angle lens". It has 9 elements
with spherical surfaces only. The focal length is 1 mm at f/3.5.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.035 behind surface 9, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3 | 0.03 | 1.65 | element 1 |
| 2 | 0.98 | 0.01 | air |  |
| 3 | 0.92 | 0.03 | 1.7 | element 2 |
| 4 | 0.465 | 0.23 | air |  |
| 5 | 0.7 | 0.5 | 1.8 | element 3 |
| 6 | 0.465 | 0.04 | air |  |
| 7 | 0.6 | 0.15 | 1.7 | element 4 |
| 8 | -0.4 | 0.03 | 1.58 | element 5 |
| 9 | 3 | 0.07 | air |  |
| 10 | 2.37931 | 0.0385 | 1.46 | element 6 |
| 11 | 0.5 | 0.4935 | 1.69 | element 7 |
| 12 | -0.35 | 0.04 | 1.85 | element 8 |
| 13 | -0.7 | 0.337 | air |  |
| 14 | -0.4 | 0.08 | 1.6 | element 9 |
| 15 | -1.54183 | 0.3285 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 2 in text.md |
| bf | paraxial focus from the last surface |  | 0.3285 | mm | 0.006 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent says that a diaphragm may stand in this space.
- The table was read by an AI from the text of the patent and traced before it was taken.
