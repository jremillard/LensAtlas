# Reproduction lens, 3 elements, 100 mm

- lens: US6259570B1/example-5
- source: US6259570B1
- example: Example 5, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 18.62
- magnification: -0.09449
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens". It has 3
elements with spherical surfaces only. The focal length is 100 mm, with a half field of 18.62
degrees. It is used at a magnification of -0.09449.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at a distance of 1134.2 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 18.624 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.34 | 24.81 | 1.4923 / 57.5 | element 1 |
| 2 | 150.96 | 1.98 | air |  |
| 3 | -31.95 | 3.61 | 1.5883 / 30.3 | element 2 |
| 4 | 57.01 | 0.36 | air |  |
| 5 | infinity | 9.26 | air | stop |
| 6 | 176.61 | 13.83 | 1.7162 / 53.9 | element 3 |
| 7 | -49.63 | 76.0474 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.09449, like the distance of the
  image.
- Asphere: The text has no aspheric coefficients for this example: where Table 10 should be, the
  lens table is printed a second time. The PDF could not be loaded (the servers refused the
  request). The surfaces marked with an asterisk are therefore given as spheres, and the lens does
  not focus as designed.
