# Reproduction lens, 3 elements, 100 mm

- lens: US6259570B1/example-8
- source: US6259570B1
- example: Example 8, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 22.25
- magnification: -0.126
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens". It has 3
elements with spherical surfaces only. The focal length is 100 mm, with a half field of 22.25
degrees. It is used at a magnification of -0.126.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 873.034 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 22.253 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.31 | 21.59 | 1.4923 / 57.5 | element 1 |
| 2 | 85.04 | 1.87 | air |  |
| 3 | -34.11 | 3.63 | 1.5883 / 30.3 | element 2 |
| 4 | 68.34 | 0.36 | air |  |
| 5 | infinity | 5.8 | air | stop |
| 6 | 164.14 | 19.41 | 1.7162 / 53.9 | element 3 |
| 7 | -52.43 | 81.6958 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 8 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.126, like the distance of the
  image.
- Asphere: The text has no aspheric coefficients for this example: where Table 16 should be, the
  lens table is printed a second time. The PDF could not be loaded (the servers refused the
  request). The surfaces marked with an asterisk are therefore given as spheres, and the lens does
  not focus as designed.
