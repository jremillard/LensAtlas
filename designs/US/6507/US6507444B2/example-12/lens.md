# Reproduction lens, 4 elements, 30.97 mm, f/5.6

- lens: US6507444B2/example-12
- source: US6507444B2
- example: Example 12, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.97
- f_number: 5.6
- half_field_deg: 29.65
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 4 elements and one aspheric surface. The focal length is 30.97 mm at
f/5.6, with a half field of 29.65 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 198.999 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.348 | 2.02 | 1.729 / 54.7 | element 1 |
| 2 | 60.704 | 0.66 | air |  |
| 3 | -50.304 | 1 | 1.689 / 31.1 | element 2, asphere |
| 4 | 13.832 | 2.46 | air |  |
| 5 | infinity | 0.22 | air | stop |
| 6 | 24.031 | 8 | 1.786 / 44.2 | element 3 |
| 7 | -31.822 | 8.8 | air |  |
| 8 | -9.106 | 2.63 | 1.689 / 31.1 | element 4 |
| 9 | -15.804 | 16.1019 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.003 | -3.132E-05 | 3.39E-06 | 1.568E-07 | 2.879E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.97 | mm | 0.124 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
