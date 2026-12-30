# Rear converter lens of a shift adapter, 5 elements, 1.45 x

- lens: US5194988A/embodiment
- source: US5194988A
- example: Table for figure 9 in text.md
- type: shift converter lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: -175.17
- wavelength_um: 0.5876
- reading: AI

## Description

A shift converter lens by Carl-Zeiss-Stiftung from the patent "Device for correcting perspective
distortions". It has 5 elements with spherical surfaces only. The focal length is -175.17 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given. Use surface 1.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 282.323 | 1.443 | 1.835 / 43 | element 1 |
| 2 | 56.71 | 6.083 | 1.601 / 38.2 | element 2 |
| 3 | -40.481 | 0.502 | air |  |
| 4 | -51.576 | 1.432 | 1.835 / 43 | element 3 |
| 5 | 199.534 | 0.29 | air |  |
| 6 | 108.734 | 3.868 | 1.626 / 35.7 | element 4 |
| 7 | -128.362 | 2.923 | air |  |
| 8 | -47.085 | 1.676 | 1.782 / 37.2 | element 5 |
| 9 | -117.657 | -175.2822 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -175.75 | mm | 0.7 | printed | table for figure 9 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- This lens sits behind a camera lens and enlarges its image 1.45 times, so that the camera lens can
  be shifted. Alone it forms no real image; the last thickness is the virtual image of a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.
