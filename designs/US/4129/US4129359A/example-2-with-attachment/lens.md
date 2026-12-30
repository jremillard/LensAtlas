# Camera lens with a 2x extending attachment behind it

- lens: US4129359A/example-2-with-attachment
- source: US4129359A
- example: Table 1 and Table 5 (Example 2) in text.md
- type: camera lens with teleconverter
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with teleconverter by Canon Kabushiki Kaisha from the patent "Extending attachment
lens". It has 12 elements with spherical surfaces only. The focal length is 2 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.75095 | 0.062 | 1.8061 / 40.7 | element 1 |
| 2 | 2.8513 | 0.0058 | air |  |
| 3 | 0.41975 | 0.1532 | 1.60342 / 38 | element 2 |
| 4 | infinity | 0.0291 | 1.7552 / 27.5 | element 3 |
| 5 | 0.29326 | 0.2576 | air |  |
| 6 | -0.28668 | 0.0213 | 1.72825 / 28.3 | element 4 |
| 7 | 8.7237 | 0.0969 | 1.8061 / 40.7 | element 5 |
| 8 | -0.37713 | 0.0019 | air |  |
| 9 | 5.4811 | 0.0581 | 1.8061 / 40.7 | element 6 |
| 10 | -0.89548 | 0.018 | air |  |
| 11 | 0.88916 | 0.0678 | 1.59551 / 39.2 | element 7 |
| 12 | -0.70293 | 0.0194 | 1.883 / 41 | element 8 |
| 13 | 0.36473 | 0.0136 | air |  |
| 14 | 0.41664 | 0.1163 | 1.61293 / 37 | element 9 |
| 15 | -0.39847 | 0.0194 | air |  |
| 16 | -0.47409 | 0.0194 | 1.7725 / 49.7 | element 10 |
| 17 | 1.50314 | 0.1801 | air |  |
| 18 | 0.6812 | 0.1686 | 1.50657 / 62 | element 11 |
| 19 | -0.68208 | 0.0029 | air |  |
| 20 | -1.28661 | 0.0252 | 1.7725 / 49.7 | element 12 |
| 21 | 1.09957 | 0.739145 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.008 | printed | Table 1 and Table 5 (Example 2) in text.md |
| f_a | focal length of the attachment lens | surfaces 11 to 21 | -1.0145 | mm | 0.002 | printed | text.md, Table 7: f_A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Basic lens (surfaces 1 to 10) and attachment (surfaces 11 to 21) together; the space between them
  is the printed d0 = 0.018. Lengths are for a focal length of 1 of the basic lens.
- Radius R6 is printed as +0.28668. Used: -0.28668: the printed Petzval number of this surface
  (-1.4696) is negative, and only then the lens has the printed focal length and image distance.
- Radius r8 is printed as 1.68120. Used: 0.68120. With it the printed Petzval number of this surface
  (0.9885) and the focal length of the attachment (-1.0145) come out.
- The table was read by an AI from the text of the patent and traced before it was taken.
