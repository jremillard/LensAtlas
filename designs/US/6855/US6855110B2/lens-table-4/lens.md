# Endoscope objective, 2 elements, 1 mm

- lens: US6855110B2/lens-table-4
- source: US6855110B2
- example: Example 4 in text.md
- type: endoscope objective
- elements: 2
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

- Object at a distance of 10.0937 from surface 1.
- Stop: surface 2.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.0372 | 1.883 / 40.76 | prism |
| 2 | infinity | 0.0926 | air | stop |
| 3 | -0.6631 | 0.9568 | 1.883 / 40.76 | element 1 |
| 4 | -0.8176 | 0.0926 | air |  |
| 5 | 1.6107 | 0.926 | 1.514 / 75 | element 2 |
| 6 | infinity | 0.3704 | 1.883 / 40.76 | filter or cover glass |
| 7 | infinity | 0.1852 | air |  |
| 8 | infinity | 0.7408 | 1.883 / 40.76 | filter or cover glass |
| 9 | infinity | 0.463 | 1.497 / 81.54 | filter or cover glass |
| 10 | infinity | 0.0278 | air |  |
| 11 | infinity | 0.0037 | air |  |
| 12 | infinity | 0.0001158798 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lengths are for a focal length of 1.
- The endoscope has two such systems side by side for a stereo picture. The glass block in front of
  the stop is a prism with two mirrors that shifts the axis sideways by 0.518; here it is unfolded.
- The index 1.49700 stands in the line of the space of 0.0278 (surface 10), and the space of 0.4630
  (surface 9) has none. Used here: glass between surfaces 9 and 10, air behind surface 10, as in the
  other examples. The image then lies on the last surface to 0.0001. As printed it would lie 0.14 in
  front of it.
- The table was read by an AI from the text of the patent and traced before it was taken.
