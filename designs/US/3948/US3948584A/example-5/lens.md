# Camera lens, 6 elements, 1 mm, f/1.6

- lens: US3948584A/example-5
- source: US3948584A
- example: Example 5 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.6
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High speed lens having short back focus and
compact rear member". It has 6 elements with spherical surfaces only. The focal length is 1 mm at
f/1.6.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.0955 behind surface 7, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.7 | 0.14 | 1.65 | element 1 |
| 2 | infinity | 0.002 | air |  |
| 3 | 0.49 | 0.13 | 1.65 | element 2 |
| 4 | 1.4 | 0.035 | air |  |
| 5 | infinity | 0.115 | 1.75 | element 3 |
| 6 | -0.7 | 0.04 | 1.7 | element 4 |
| 7 | 0.261 | 0.191 | air |  |
| 8 | -0.268 | 0.048 | 1.74 | element 5 |
| 9 | -0.347 | 0.002 | air |  |
| 10 | 1.502 | 0.0902 | 1.72 | element 6 |
| 11 | -0.55108 | 0.4426 | air | to the image |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 5 in text.md |
| bf | paraxial focus from the last surface |  | 0.4426 | mm | 0.006 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the patent marks this space as the central one, CS, where the diaphragm stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
