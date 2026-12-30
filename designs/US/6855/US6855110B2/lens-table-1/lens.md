# Endoscope objective, 4 elements, 1 mm

- lens: US6855110B2/lens-table-1
- source: US6855110B2
- example: Example 1 in text.md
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

- Object at a distance of 13.6896 from surface 1.
- Stop: surface 7.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.04381 | 1.883 / 40.78 | element 1 |
| 2 | 0.8436 | 0.2409 | air |  |
| 3 | infinity | 0.4275 | air |  |
| 4 | 1.9713 | 0.6727 | 1.84666 / 23.78 | element 2 |
| 5 | 0.9857 | 1.3142 | 1.51633 / 64.14 | element 3 |
| 6 | -1.3015 | 0.7051 | air |  |
| 7 | infinity | 0.1095 | air | stop |
| 8 | 2.2431 | 0.8785 | 1.788 / 47.37 | element 4 |
| 9 | infinity | 0.0329 | air |  |
| 10 | infinity | 1.3142 | 1.514 / 75 | filter or cover glass |
| 11 | infinity | 0.0329 | air |  |
| 12 | infinity | 0.4381 | 1.883 / 40.76 | filter or cover glass |
| 13 | infinity | 0.219 | air |  |
| 14 | infinity | 0.8761 | 1.883 / 40.76 | filter or cover glass |
| 15 | infinity | 0.3286 | 1.497 / 81.61 | filter or cover glass |
| 16 | infinity | 0.0329 | air |  |
| 17 | infinity | 0.0008550645 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths are for a focal length of 1.
- The endoscope has two such systems side by side for a stereo picture. The convex lens behind the
  stop is shifted sideways by 0.3356 against the lenses in front of it, which brings both pictures
  onto one image sensor. The table here is the lens without the shift.
- The table was read by an AI from the text of the patent and traced before it was taken.
