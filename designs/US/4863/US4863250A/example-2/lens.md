# Laser scanning lens, 7 elements, 750.7 mm, f/50

- lens: US4863250A/example-2
- source: US4863250A
- example: Example 2 in text.md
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
- Stop: 64.98 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -110 | 26.03 | 1.51454 / 54.7 | element 1 |
| 2 | -937.216 | 7.54 | air |  |
| 3 | -323.053 | 38 | 1.48749 / 70.2 | element 2 |
| 4 | -191.602 | 1 | air |  |
| 5 | 1120.729 | 30.98 | 1.6485 / 53 | element 3 |
| 6 | -204.127 | 27.63 | air |  |
| 7 | 2032.027 | 38 | 1.6968 / 55.5 | element 4 |
| 8 | -1505.848 | 50.89 | air |  |
| 9 | -202.801 | 13 | 1.80518 / 25.4 | element 5 |
| 10 | -442.114 | 640.44 | air |  |
| 11 | infinity | 71.04 | 1.51633 / 64.1 | element 6 |
| 12 | -1113.82 | 8 | air |  |
| 13 | 1113.82 | 71.04 | 1.51633 / 64.1 | element 7 |
| 14 | infinity | 139.1863 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 750.7 | mm | 3 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil in front of surface 1 is the place of the rotating mirror. The scan angle and
  the laser wavelength are not in the text.
- The lens has two plates with a large radius close to the image, the last unit.
- The table was read by an AI from the text of the patent and traced before it was taken.
