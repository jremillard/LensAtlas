# Camera lens, 5 elements, 1 mm, f/2

- lens: US3948584A/example-9
- source: US3948584A
- example: Example 9 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Carl-Zeiss-Stiftung from the patent "High speed lens having short back focus and
compact rear member". It has 5 elements with spherical surfaces only. The focal length is 1 mm at
f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 0.097435 behind surface 6, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.49593 | 0.09933 | 1.6228 / 56.93 | element 1 |
| 2 | infinity | 0.001516 | air |  |
| 3 | 0.37189 | 0.098572 | 1.6228 / 56.93 | element 2 |
| 4 | 0.88834 | 0.020473 | air |  |
| 5 | 3.96836 | 0.117528 | 1.7552 / 27.58 | element 3 |
| 6 | 0.21523 | 0.19487 | air |  |
| 7 | -0.38552 | 0.028055 | 1.65113 / 55.89 | element 4 |
| 8 | -0.67092 | 0.013648 | air |  |
| 9 | 1.49124 | 0.041704 | 1.68273 / 44.51 | element 5 |
| 10 | -0.48884 | 0.4387 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 9 in text.md |
| bf | paraxial focus from the last surface |  | 0.4387 | mm | 0.006 | printed | Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The thickness T1 is printed as 0.9933. Used: 0.09933. With it the focal length and the image
  distance are the printed ones.
- Stop: the patent marks this space as the central one, CS, where the diaphragm stands.
- The table was read by an AI from the text of the patent and traced before it was taken.
