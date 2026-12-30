# Laser scanning lens, 7 elements, 749.35 mm, f/50

- lens: US4863250A/example-4
- source: US4863250A
- example: Example 4 in text.md
- type: laser scanning lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 749.35
- f_number: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A laser scanning lens by ? from the patent "F..theta. lens system". It has 7 elements with spherical
surfaces only. The focal length is 749.35 mm at f/50.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 78.46 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -111.215 | 21.59 | 1.63854 / 55.4 | element 1 |
| 2 | -690.464 | 8.25 | air |  |
| 3 | -290.18 | 38 | 1.48749 / 70.2 | element 2 |
| 4 | -180.385 | 1 | air |  |
| 5 | 1321.4 | 34.22 | 1.6968 / 55.5 | element 3 |
| 6 | -217.968 | 37.82 | air |  |
| 7 | 1103.738 | 26.95 | 1.48749 / 70.2 | element 4 |
| 8 | -608.753 | 55.8 | air |  |
| 9 | -218.895 | 13 | 1.74 / 28.3 | element 5 |
| 10 | -617.952 | 636.49 | air |  |
| 11 | 1182.039 | 65.96 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 56.18 | air |  |
| 13 | 1182.039 | 65.96 | 1.51633 / 64.1 | element 7 |
| 14 | infinity | 130.3689 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 749.35 | mm | 3 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil in front of surface 1 is the place of the rotating mirror. The scan angle and
  the laser wavelength are not in the text.
- The lens has two plates with a large radius close to the image, the last unit.
- The table was read by an AI from the text of the patent and traced before it was taken.
