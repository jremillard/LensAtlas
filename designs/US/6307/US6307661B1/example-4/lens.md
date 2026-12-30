# Reproduction lens, 5 elements, 30.59 mm, f/5

- lens: US6307661B1/example-4
- source: US6307661B1
- example: Example 4, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.59
- f_number: 5
- half_field_deg: 30
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Color imaging reading apparatus". It
has 5 elements and one aspheric surface. The focal length is 30.59 mm at f/5, with a half field of
30 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 193.21 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.201 | 1.87 | 1.772 / 49.6 | element 1 |
| 2 | 35.993 | 1.26 | air |  |
| 3 | -46.836 | 2.3 | 1.64 / 34.5 | element 2 |
| 4 | 22.827 | 3.14 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 18.418 | 6.27 | 1.772 / 49.6 | element 3 |
| 7 | -19.587 | 0.35 | air |  |
| 8 | -13.708 | 5.74 | 1.847 / 23.8 | element 4 |
| 9 | -18.096 | 7.31 | air |  |
| 10 | -11.562 | 1 | 1.699 / 30.1 | element 5, asphere |
| 11 | -26.668 | 18.3866 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0 | -4.154E-06 | 5.351E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.59 | mm | 0.122 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
