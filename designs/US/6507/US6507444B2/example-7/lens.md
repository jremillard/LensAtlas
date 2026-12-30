# Reproduction lens, 5 elements, 30.34 mm, f/5.6

- lens: US6507444B2/example-7
- source: US6507444B2
- example: Example 7, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 30.34
- f_number: 5.6
- half_field_deg: 30.2
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 5 elements and one aspheric surface. The focal length is 30.34 mm at
f/5.6, with a half field of 30.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 196.597 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.551 | 1.54 | 1.729 / 54.7 | element 1 |
| 2 | 22.296 | 0.81 | air |  |
| 3 | -35.874 | 1.75 | 1.689 / 31.1 | element 2, asphere |
| 4 | 24.514 | 1.71 | air |  |
| 5 | infinity | 0.27 | air | stop |
| 6 | 18.113 | 5.72 | 1.772 / 49.6 | element 3 |
| 7 | -18.293 | 0.59 | air |  |
| 8 | -10.575 | 3.46 | 1.755 / 27.5 | element 4 |
| 9 | -12.413 | 6.1 | air |  |
| 10 | -8.35 | 1.07 | 1.603 / 38 | element 5 |
| 11 | -24.38 | 18.9151 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.031 | -6.438E-06 | 1.3E-06 | -4.079E-08 | 8.179E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 30.34 | mm | 0.121 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
