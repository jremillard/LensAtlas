# Camera lens with a 2x extending attachment behind it

- lens: US4129359A/example-1-with-attachment
- source: US4129359A
- example: Table 1 and Table 3 (Example 1) in text.md
- type: camera lens with teleconverter
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2
- f_number: 5.6
- half_field_deg: 12.2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens with teleconverter by Canon Kabushiki Kaisha from the patent "Extending attachment
lens". It has 12 elements with spherical surfaces only. The focal length is 2 mm at f/5.6, with a
half field of 12.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 12.2 degrees.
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
| 11 | 2.3245 | 0.0678 | 1.62004 / 36.3 | element 7 |
| 12 | -0.5623 | 0.0194 | 1.883 / 41 | element 8 |
| 13 | 0.36152 | 0 | air |  |
| 14 | 0.36152 | 0.1453 | 1.62004 / 36.3 | element 9 |
| 15 | -0.44218 | 0.0586 | air |  |
| 16 | -0.50757 | 0.0194 | 1.7725 / 49.7 | element 10 |
| 17 | 3.1625 | 0.1234 | air |  |
| 18 | 0.62789 | 0.1453 | 1.51835 / 60.3 | element 11 |
| 19 | -0.7331 | 0.0039 | air |  |
| 20 | -1.1643 | 0.0252 | 1.7725 / 49.7 | element 12 |
| 21 | 1.1361 | 0.7477141 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2 | mm | 0.008 | printed | Table 1 and Table 3 (Example 1) in text.md |
| f_a | focal length of the attachment lens | surfaces 11 to 21 | -0.966 | mm | 0.002 | printed | text.md, Table 7: f_A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Basic lens (surfaces 1 to 10) and attachment (surfaces 11 to 21) together; the space between them
  is the printed d0 = 0.018. Lengths are for a focal length of 1 of the basic lens.
- Radius R6 is printed as +0.28668. Used: -0.28668: the printed Petzval number of this surface
  (-1.4696) is negative, and only then the lens has the printed focal length and image distance.
- The index n2 is printed as 1.8300. Used: 1.88300, as in example 2 with the same Abbe number. With
  it the focal length is 2.002 and that of the attachment -0.9658 (printed 2.0 and -0.9660), as
  printed they are 1.49 and -1.31.
- The table was read by an AI from the text of the patent and traced before it was taken.
