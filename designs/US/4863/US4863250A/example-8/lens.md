# Laser scanning lens, 8 elements, 750.51 mm, f/50

- lens: US4863250A/example-8
- source: US4863250A
- example: Example 8 in text.md
- type: laser scanning lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 750.51
- f_number: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A laser scanning lens by ? from the patent "F..theta. lens system". It has 8 elements with spherical
surfaces only. The focal length is 750.51 mm at f/50.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 108 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -104.848 | 18.01 | 1.51112 / 60.5 | element 1 |
| 2 | 1227.93 | 38 | 1.72342 / 38 | element 2 |
| 3 | -495.112 | 4.55 | air |  |
| 4 | -568.344 | 40 | 1.48749 / 70.2 | element 3 |
| 5 | -195.633 | 17.17 | air |  |
| 6 | -953.79 | 13 | 1.80518 / 25.4 | element 4 |
| 7 | 777.368 | 10.59 | air |  |
| 8 | 948.224 | 51.19 | 1.48749 / 70.2 | element 5 |
| 9 | -337.32 | 1.5 | air |  |
| 10 | 2331.561 | 33.29 | 1.6968 / 55.5 | element 6 |
| 11 | -752.8 | 978.03 | air |  |
| 12 | infinity | 50 | 1.51633 / 64.1 | element 7 |
| 13 | -2269.202 | 8 | air |  |
| 14 | 2269.202 | 50 | 1.51633 / 64.1 | element 8 |
| 15 | infinity | 79.1669 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 750.51 | mm | 3 | printed | Example 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil in front of surface 1 is the place of the rotating mirror. The scan angle and
  the laser wavelength are not in the text.
- The lens has two plates with a large radius close to the image, the last unit.
- The table was read by an AI from the text of the patent and traced before it was taken.
