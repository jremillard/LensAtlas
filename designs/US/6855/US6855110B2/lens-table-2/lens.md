# Endoscope objective, 4 elements, 1 mm

- lens: US6855110B2/lens-table-2
- source: US6855110B2
- example: Example 2 in text.md
- type: endoscope objective
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- wavelength_um: 0.5876
- reading: AI

## Description

An objective for the tip of a stereo endoscope, which also measures distances. Two of them share one
image sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 10.1672 from surface 1.
- Stop: surface 11.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3804 | 1.883 / 40.76 | filter or cover glass |
| 2 | infinity | 0.1902 | air |  |
| 3 | infinity | 2.258 | 1.883 / 40.76 | prism |
| 4 | infinity | 0.1303 | air |  |
| 5 | infinity | 0.3804 | 1.883 / 40.78 | element 1 |
| 6 | 0.8526 | 0.2092 | air |  |
| 7 | infinity | 0.3215 | air |  |
| 8 | 1.712 | 0.499 | 1.84666 / 23.78 | element 2 |
| 9 | 0.856 | 1.1413 | 1.51633 / 64.14 | element 3 |
| 10 | -1.1315 | 0.716 | air |  |
| 11 | infinity | 0.0951 | air | stop |
| 12 | 2.0201 | 0.763 | 1.788 / 47.37 | element 4 |
| 13 | infinity | 0.0285 | air |  |
| 14 | infinity | 1.1413 | 1.514 / 75 | filter or cover glass |
| 15 | infinity | 0.0285 | air |  |
| 16 | infinity | 0.3804 | 1.883 / 40.76 | filter or cover glass |
| 17 | infinity | 0.1902 | air |  |
| 18 | infinity | 0.7609 | 1.883 / 40.76 | filter or cover glass |
| 19 | infinity | 0.2853 | 1.497 / 81.61 | filter or cover glass |
| 20 | infinity | 0.0285 | air |  |
| 21 | infinity | 6.6869e-05 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths are for a focal length of 1.
- The endoscope has two such systems side by side for a stereo picture. The convex lens behind the
  stop is shifted sideways by 0.39 against the lenses in front of it, which brings both pictures
  onto one image sensor. The table here is the lens without the shift.
- The table was read by an AI from the text of the patent and traced before it was taken.
