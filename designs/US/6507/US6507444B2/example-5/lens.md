# Reproduction lens, 5 elements, 31.51 mm, f/5

- lens: US6507444B2/example-5
- source: US6507444B2
- example: Example 5, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.51
- f_number: 5
- half_field_deg: 29.25
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 5 elements and one aspheric surface. The focal length is 31.51 mm at
f/5, with a half field of 29.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 196.575 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.557 | 3.58 | 1.652 / 58.6 | element 1 |
| 2 | 18.751 | 0.72 | air |  |
| 3 | -27.236 | 1.5 | 1.72 / 34.7 | element 2 |
| 4 | 40.601 | 0.19 | air |  |
| 5 | infinity | 0.71 | air | stop |
| 6 | 23.6 | 2.4 | 1.755 / 52.3 | element 3 |
| 7 | -17.223 | 0.27 | air |  |
| 8 | -13.331 | 2.97 | 1.755 / 27.5 | element 4 |
| 9 | -16.817 | 5.68 | air |  |
| 10 | -8.033 | 1 | 1.648 / 33.8 | element 5 |
| 11 | -10.513 | 24.2953 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | 0.028 | -2.48E-05 | -1.387E-07 | 3.712E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.51 | mm | 0.126 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
