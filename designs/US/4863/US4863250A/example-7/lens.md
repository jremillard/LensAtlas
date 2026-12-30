# Laser scanning lens, 7 elements, 750.7 mm, f/50

- lens: US4863250A/example-7
- source: US4863250A
- example: Example 7 in text.md
- type: laser scanning lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 750.7
- f_number: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A laser scanning lens by ? from the patent "F..theta. lens system". It has 7 elements with spherical
surfaces only. The focal length is 750.7 mm at f/50.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 78.95 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -108.692 | 19.2 | 1.50977 / 62.1 | element 1 |
| 2 | -3306.621 | 6.8 | air |  |
| 3 | -601.838 | 33.47 | 1.48749 / 70.2 | element 2 |
| 4 | -172.232 | 2 | air |  |
| 5 | 3551.572 | 27.79 | 1.8044 / 39.6 | element 3 |
| 6 | -226.013 | 70.98 | air |  |
| 7 | -220.019 | 12 | 1.80518 / 25.4 | element 4 |
| 8 | -5930.015 | 26.78 | air |  |
| 9 | -5458.181 | 34.36 | 1.72916 / 54.7 | element 5 |
| 10 | -364.192 | 695.12 | air |  |
| 11 | infinity | 60.9 | 1.51633 / 64.1 | element 6 |
| 12 | -1279.349 | 8 | air |  |
| 13 | 1279.349 | 60.9 | 1.51633 / 64.1 | element 7 |
| 14 | infinity | 181.0897 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 750.7 | mm | 3 | printed | Example 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil in front of surface 1 is the place of the rotating mirror. The scan angle and
  the laser wavelength are not in the text.
- The lens has two plates with a large radius close to the image, the last unit.
- The table was read by an AI from the text of the patent and traced before it was taken.
