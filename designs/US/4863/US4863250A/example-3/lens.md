# Laser scanning lens, 8 elements, 750.65 mm, f/50

- lens: US4863250A/example-3
- source: US4863250A
- example: Example 3 in text.md
- type: laser scanning lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 750.65
- f_number: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A laser scanning lens by ? from the patent "F..theta. lens system". It has 8 elements with spherical
surfaces only. The focal length is 750.65 mm at f/50.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 77 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -118.298 | 10 | 1.58913 / 61 | element 1 |
| 2 | 1807.895 | 8.11 | 1.68893 / 31.1 | element 2 |
| 3 | -893.566 | 9.62 | air |  |
| 4 | -232.653 | 38.45 | 1.497 / 81.6 | element 3 |
| 5 | -175.708 | 1 | air |  |
| 6 | 5316.991 | 26.04 | 1.7725 / 49.6 | element 4 |
| 7 | -267.213 | 7.12 | air |  |
| 8 | 2922.684 | 39.84 | 1.497 / 81.6 | element 5 |
| 9 | -228.526 | 31.42 | air |  |
| 10 | -206.286 | 13 | 1.74 / 28.3 | element 6 |
| 11 | -730.225 | 738.62 | air |  |
| 12 | infinity | 62.97 | 1.51633 / 64.1 | element 7 |
| 13 | -1227.262 | 8 | air |  |
| 14 | 1227.262 | 62.97 | 1.51633 / 64.1 | element 8 |
| 15 | infinity | 153.3942 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 750.65 | mm | 3 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil in front of surface 1 is the place of the rotating mirror. The scan angle and
  the laser wavelength are not in the text.
- The lens has two plates with a large radius close to the image, the last unit.
- The table was read by an AI from the text of the patent and traced before it was taken.
