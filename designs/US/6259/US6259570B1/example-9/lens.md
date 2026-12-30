# Reproduction lens, 3 elements, 100 mm

- lens: US6259570B1/example-9
- source: US6259570B1
- example: Example 9, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 18.43
- magnification: -0.09449
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens". It has 3
elements and 3 aspheric surfaces. The focal length is 100 mm, with a half field of 18.43 degrees. It
is used at a magnification of -0.09449.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 1128.51 from surface 1.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 18.427 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.02 | 12.03 | 1.7162 / 53.9 | element 1 |
| 2 | infinity | 8.71 | air |  |
| 3 | infinity | 0.58 | air | stop |
| 4 | -68.07 | 2.36 | 1.5883 / 30.3 | element 2 |
| 5 | 25.8 | 8.7 | air | asphere |
| 6 | 13896.75 | 14.29 | 1.4923 / 57.5 | element 3, asphere |
| 7 | -26.93 | 85.7653 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 5 | 0.919175 | -1.6817486E-06 | 3.8987126E-10 | 1.3296576E-13 |
| 6 | -9.3993351 | -9.134356E-06 | 7.3380607E-10 | -9.9361021E-14 |
| 7 | 0.764768 | -8.6068086E-07 | -1.1532025E-09 | 1.5027847E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.09449, like the distance of the
  image.
