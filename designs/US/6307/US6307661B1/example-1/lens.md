# Reproduction lens, 4 elements, 28.94 mm, f/5

- lens: US6307661B1/example-1
- source: US6307661B1
- example: Example 1, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.94
- f_number: 5
- half_field_deg: 28.55
- magnification: -0.165
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Color imaging reading apparatus". It
has 4 elements and 2 aspheric surfaces. The focal length is 28.94 mm at f/5, with a half field of
28.55 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 203.474 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.55 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.798 | 1.8 | 1.7725 / 49.6 | element 1 |
| 2 | 32.531 | 1.43 | air |  |
| 3 | -83.772 | 1 | 1.72151 / 29.2 | element 2 |
| 4 | 11.75 | 0.66 | air |  |
| 5 | infinity | 0.95 | air | stop |
| 6 | 24.462 | 6.66 | 1.7725 / 49.6 | element 3 |
| 7 | -33.061 | 4.9 | air |  |
| 8 | -6.567 | 1.14 | 1.53041 / 55.5 | element 4, asphere |
| 9 | -8.085 | 19.3872 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.216 | -9.555E-05 | -1.765E-06 | 3.462E-08 | -5.333E-10 |
| 9 | 0 | -2.592E-05 | -1.313E-07 | 7.835E-09 | 1.952E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.94 | mm | 0.116 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.165, like the distance of the
  image.
