# Reproduction lens, 4 elements, 30.59 mm, f/4.5

- lens: US6507444B2/example-9
- source: US6507444B2
- example: Example 9, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.59
- f_number: 4.5
- half_field_deg: 29.4
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 4 elements and 2 aspheric surfaces. The focal length is 30.59 mm at
f/4.5, with a half field of 29.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 191.838 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.379 | 1.94 | 1.697 / 55.5 | element 1 |
| 2 | 29.171 | 1.02 | air |  |
| 3 | -54.162 | 2.56 | 1.699 / 30.1 | element 2 |
| 4 | 18.311 | 0.79 | air |  |
| 5 | infinity | 0.77 | air | stop |
| 6 | 18.884 | 8.13 | 1.786 / 44.2 | element 3 |
| 7 | -31.726 | 3.98 | air | asphere |
| 8 | -9.155 | 2.37 | 1.699 / 30.1 | element 4 |
| 9 | -14.823 | 21.4087 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.01 | 2.456E-06 | 6.119E-08 | 0 | 0 |
| 9 | 0.131 | 3.195E-05 | 8.106E-08 | 2.901E-09 | -1.453E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.59 | mm | 0.122 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
