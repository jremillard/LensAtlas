# Reproduction lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-44
- source: US5311364A
- example: Example 44, in text.md
- type: reproduction lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 43
- f_number: 3
- half_field_deg: 20
- magnification: -0.1102
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Ricoh Company, Ltd. from the patent "Reading lens for scanner". It has 6
elements and 2 aspheric surfaces. The focal length is 43 mm at f/3, with a half field of 20 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 406.114 from surface 1.
- Stop: 6.02 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.99 | 5.615 | 1.72916 / 54.68 | element 1, asphere |
| 2 | 107.615 | 1 | 1.78472 / 25.71 | element 2 |
| 3 | 46.543 | 0.1 | air |  |
| 4 | 16.109 | 4.278 | 1.8466 / 23.89 | element 3 |
| 5 | 10.328 | 12.04 | air |  |
| 6 | -8.885 | 2.744 | 1.74077 / 27.79 | element 4 |
| 7 | -12.654 | 0.1 | air |  |
| 8 | -138.272 | 1 | 1.68893 / 31.08 | element 5 |
| 9 | 70.457 | 6.579 | 1.72916 / 54.68 | element 6 |
| 10 | -18.857 | 26.571 | air | asphere |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.030353 | -1.7896E-06 | 4.13597E-09 | -6.21596E-11 | 4.1123E-14 |
| 10 | -0.099744 | 4.901E-06 | -1.17977E-08 | 1.59978E-10 | -2.5244E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | lens table of Example 44 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1102, like the distance of the
  image.
- Stop: the text says that it is between the third and the fourth lens.
