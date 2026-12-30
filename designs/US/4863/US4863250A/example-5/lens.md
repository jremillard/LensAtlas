# Laser scanning lens, 6 elements, 749.92 mm, f/50

- lens: US4863250A/example-5
- source: US4863250A
- example: Example 5 in text.md
- type: laser scanning lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 749.92
- f_number: 50
- wavelength_um: 0.5876
- reading: AI

## Description

A laser scanning lens by ? from the patent "F..theta. lens system". It has 6 elements with spherical
surfaces only. The focal length is 749.92 mm at f/50.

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
| 1 | -118.307 | 12.2 | 1.63854 / 55.4 | element 1 |
| 2 | -758.972 | 12.83 | air |  |
| 3 | -267.384 | 34.29 | 1.48749 / 70.2 | element 2 |
| 4 | -184.928 | 6.53 | air |  |
| 5 | 1246.961 | 48.52 | 1.6968 / 55.5 | element 3 |
| 6 | -219.951 | 44.16 | air |  |
| 7 | 1221.674 | 31.57 | 1.48749 / 70.2 | element 4 |
| 8 | -519.997 | 31.41 | air |  |
| 9 | -226.019 | 14 | 1.74 / 28.3 | element 5 |
| 10 | -568.064 | 728.5 | air |  |
| 11 | 875.046 | 89.82 | 1.51633 / 64.1 | element 6 |
| 12 | infinity | 129.1759 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 749.92 | mm | 3 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The entrance pupil in front of surface 1 is the place of the rotating mirror. The scan angle and
  the laser wavelength are not in the text.
- The last unit is one large lens close to the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
