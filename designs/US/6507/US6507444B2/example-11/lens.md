# Reproduction lens, 4 elements, 31.5 mm, f/5

- lens: US6507444B2/example-11
- source: US6507444B2
- example: Example 11, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.5
- f_number: 5
- half_field_deg: 29.25
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 4 elements and one aspheric surface. The focal length is 31.5 mm at f/5,
with a half field of 29.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 198.742 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.25 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.567 | 1.99 | 1.697 / 55.5 | element 1 |
| 2 | 23.97 | 1.55 | air |  |
| 3 | -66.875 | 1 | 1.699 / 30.1 | element 2 |
| 4 | 14.302 | 0.76 | air |  |
| 5 | infinity | 0.35 | air | stop |
| 6 | 18.337 | 7.82 | 1.786 / 44.2 | element 3 |
| 7 | -37.678 | 4.03 | air | asphere |
| 8 | -6.795 | 2.41 | 1.689 / 31.1 | element 4 |
| 9 | -9.833 | 21.5952 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.006 | 1.655E-05 | -8.545E-08 | 6.197E-09 | -2.42E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.5 | mm | 0.126 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
