# Laser scanning lens, 7 elements, 750.68 mm, f/50

- lens: US4863250A/example-1
- source: US4863250A
- example: Example 1 in text.md
- type: laser scanning lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 750.68
- f_number: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A laser scanning lens by ? from the patent "F..theta. lens system". It has 7 elements with spherical
surfaces only. The focal length is 750.68 mm at f/50.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 60.54 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -109.779 | 12.87 | 1.61405 / 55 | element 1 |
| 2 | -708.195 | 10.11 | air |  |
| 3 | -297.934 | 37.43 | 1.48749 / 70.2 | element 2 |
| 4 | -171.096 | 4.36 | air |  |
| 5 | 1454.764 | 27.87 | 1.6968 / 55.5 | element 3 |
| 6 | -206.712 | 39.87 | air |  |
| 7 | 1288.277 | 21.46 | 1.48749 / 70.2 | element 4 |
| 8 | -754.37 | 57.19 | air |  |
| 9 | -209.172 | 13 | 1.74 / 28.3 | element 5 |
| 10 | -580.912 | 618.41 | air |  |
| 11 | infinity | 84.79 | 1.51633 / 64.1 | element 6 |
| 12 | -1086.565 | 8 | air |  |
| 13 | 1086.565 | 84.79 | 1.51633 / 64.1 | element 7 |
| 14 | infinity | 132.8937 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 750.68 | mm | 3 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil in front of surface 1 is the place of the rotating mirror. The scan angle and
  the laser wavelength are not in the text.
- The lens has two plates with a large radius close to the image, the last unit.
- The table was read by an AI from the text of the patent and traced before it was taken.
