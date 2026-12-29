# Reproduction lens, 3 elements, 100 mm

- lens: US6259570B1/example-2
- source: US6259570B1
- example: Example 2, in text.md
- type: reproduction lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 100
- f_number: not given
- half_field_deg: 18.65
- magnification: -0.09449
- wavelength_um: 0.5461
- reading: program

## Description

A reproduction lens by Fuji Photo Optical Co., Ltd. from the patent "Image readout lens". It has 3
elements and 4 aspheric surfaces. The focal length is 100 mm, with a half field of 18.65 degrees. It
is used at a magnification of -0.09449.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at a distance of 1139.53 from surface 1.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 18.651 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.1 | 19.47 | 1.4923 / 57.5 | element 1, asphere |
| 2 | 57.6 | 2.81 | air | asphere |
| 3 | -27.79 | 3.62 | 1.5883 / 30.3 | element 2, asphere |
| 4 | 100.23 | 0.36 | air | asphere |
| 5 | infinity | 7.61 | air | stop |
| 6 | 210.4 | 8.97 | 1.7162 / 53.9 | element 3 |
| 7 | -43.9 | 83.7081 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0.7216907 | -1.283505E-06 | 1.15519E-09 | -1.509582E-11 |
| 2 | -13.9218207 | 1.537746E-05 | 4.118181E-09 | 3.143229E-13 |
| 3 | 0.0272158 | -1.815969E-05 | 8.323786E-10 | 4.492697E-13 |
| 4 | -0.1434858 | 1.098808E-06 | 1.456882E-09 | 9.761226E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Object distance: calculated from the printed magnification, -0.09449, like the distance of the
  image.
