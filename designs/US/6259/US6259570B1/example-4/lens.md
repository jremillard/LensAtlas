# Reproduction lens, 3 elements, 100 mm

- lens: US6259570B1/example-4
- source: US6259570B1
- example: Example 4, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 18.64
- magnification: -0.09449
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens". It has 3
elements and 3 aspheric surfaces. The focal length is 100 mm, with a half field of 18.64 degrees. It
is used at a magnification of -0.09449.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 1140.7 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 18.637 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.87 | 20.38 | 1.4923 / 57.5 | element 1, asphere |
| 2 | 82.99 | 2.33 | air | asphere |
| 3 | -30.9 | 3.62 | 1.5883 / 30.3 | element 2, asphere |
| 4 | 69.05 | 0.36 | air |  |
| 5 | infinity | 10.1 | air | stop |
| 6 | 196.51 | 8.33 | 1.7162 / 53.9 | element 3 |
| 7 | -50.94 | 78.9902 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.6341962 | -9.95387E-07 | -9.370921E-10 | -2.466861E-12 |
| 2 | -9.8621846 | 1.383991E-05 | 1.126864E-09 | 1.849443E-13 |
| 3 | 1.4700385 | -8.044464E-06 | 2.586761E-10 | 2.13606E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.09449, like the distance of the
  image.
