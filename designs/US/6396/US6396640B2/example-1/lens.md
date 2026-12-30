# Laser scanning lens, 5 elements, 10 mm

- lens: US6396640B2/example-1
- source: US6396640B2
- example: Example 1, in text.md
- type: laser scanning lens
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.83
- reading: program

## Description

A laser scanning lens by Fuji Photo Optical Co., Ltd. from the patent "Collimator lens and optical
scanning apparatus using the same". It has 5 elements with spherical surfaces only. The focal length
is 10 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 830 nm, see the notes. The Abbe number is that of the d line.

## System

- Object at infinity.
- Stop: 1.61 in front of surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.42 | 1.2 | 1.74358 / 52.3 | element 1 |
| 2 | -80.12 | 0.69 | air |  |
| 3 | -11.02 | 2.16 | 1.82172 / 23.8 | element 2 |
| 4 | 11.02 | 3.86 | 1.86661 / 40.8 | element 3 |
| 5 | -19.43 | 3.2 | air |  |
| 6 | 38.67 | 2.54 | 1.7603 / 49.6 | element 4 |
| 7 | -38.67 | 0.08 | air |  |
| 8 | 9.66 | 1.29 | 1.7603 / 49.6 | element 5 |
| 9 | 21.44 | 8.396091 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10 | mm | 0.051 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Index: The text says that the refractive index of this example is at 830 nm and the Abbe number at
  the d line.
