# Reproduction lens, 3 elements, 100 mm

- lens: US6259570B1/example-1
- source: US6259570B1
- example: Example 1, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 18.63
- magnification: -0.09449
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens". It has 3
elements and 4 aspheric surfaces. The focal length is 100 mm, with a half field of 18.63 degrees. It
is used at a magnification of -0.09449.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 1140.68 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 18.633 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.89 | 20.34 | 1.4923 / 57.5 | element 1, asphere |
| 2 | 83.2 | 2.3 | air | asphere |
| 3 | -31.23 | 3.62 | 1.5883 / 30.3 | element 2, asphere |
| 4 | 67.82 | 0.36 | air | asphere |
| 5 | infinity | 10.3 | air | stop |
| 6 | 206.94 | 8.29 | 1.7162 / 53.9 | element 3 |
| 7 | -50.44 | 79.2574 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.6452009 | -1.002311E-06 | -1.048839E-09 | -2.510659E-12 |
| 2 | -9.8186767 | 1.493939E-05 | 1.158324E-09 | 1.99226E-13 |
| 3 | 1.8169001 | -8.721766E-06 | 2.844802E-10 | 2.323274E-13 |
| 4 | -0.2636648 | -1.813194E-06 | 5.182259E-10 | 3.473458E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.09449, like the distance of the
  image.
