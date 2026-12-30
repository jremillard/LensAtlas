# Laser scanning lens, 6 elements, 750.33 mm, f/50

- lens: US4863250A/example-6
- source: US4863250A
- example: Example 6 in text.md
- type: laser scanning lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 750.33
- f_number: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A laser scanning lens by ? from the patent "F..theta. lens system". It has 6 elements with spherical
surfaces only. The focal length is 750.33 mm at f/50.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 85 in front of surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -110 | 12 | 1.62299 / 58.2 | element 1 |
| 2 | -715.309 | 13.93 | air |  |
| 3 | -290.131 | 42 | 1.58913 / 61 | element 2 |
| 4 | -195.187 | 2.01 | air |  |
| 5 | 1401.966 | 39.76 | 1.48749 / 70.2 | element 3 |
| 6 | -216.558 | 6.23 | air |  |
| 7 | 1302.92 | 37.52 | 1.48749 / 70.2 | element 4 |
| 8 | -340.807 | 100.58 | air |  |
| 9 | -227.177 | 14 | 1.74 / 28.3 | element 5 |
| 10 | -445.519 | 680.36 | air |  |
| 11 | 914.474 | 85.7 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 131.0329 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 750.33 | mm | 3 | printed | Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil in front of surface 1 is the place of the rotating mirror. The scan angle and
  the laser wavelength are not in the text.
- The last unit is one large lens close to the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
