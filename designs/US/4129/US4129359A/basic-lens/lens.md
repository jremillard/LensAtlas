# Camera lens, 6 elements, 1 mm, f/1.8

- lens: US4129359A/basic-lens
- source: US4129359A
- example: Table 1, basic lens in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.8
- half_field_deg: 22.5
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Extending attachment lens". It has 6
elements with spherical surfaces only. The focal length is 1 mm at f/1.8, with a half field of 22.5
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 22.5 degrees.
- Image plane at the printed distance, the last thickness.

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
| 10 | -0.89548 | 0.69626 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Table 1, basic lens in text.md |
| bf | paraxial focus from the last surface |  | 0.69626 | mm | 0.006 | printed | Table 1, basic lens in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lengths are for a focal length of 1.
- Radius R6 is printed as +0.28668. Used: -0.28668: the printed Petzval number of this surface
  (-1.4696) is negative, and only then the lens has the printed focal length and image distance.
- The table was read by an AI from the text of the patent and traced before it was taken.
