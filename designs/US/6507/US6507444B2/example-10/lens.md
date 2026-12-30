# Reproduction lens, 4 elements, 31.41 mm, f/5

- lens: US6507444B2/example-10
- source: US6507444B2
- example: Example 10, in text.md
- type: reproduction lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31.41
- f_number: 5
- half_field_deg: 29.3
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 4 elements and one aspheric surface. The focal length is 31.41 mm at
f/5, with a half field of 29.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 197.397 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29.3 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.643 | 2.97 | 1.697 / 55.8 | element 1 |
| 2 | 27.483 | 0.98 | air |  |
| 3 | -56.028 | 1.02 | 1.699 / 30.1 | element 2 |
| 4 | 16.202 | 0.76 | air |  |
| 5 | infinity | 0.64 | air | stop |
| 6 | 21.001 | 7.98 | 1.786 / 44.2 | element 3 |
| 7 | -28.833 | 3.53 | air |  |
| 8 | -8.8 | 2.4 | 1.689 / 31.1 | element 4, asphere |
| 9 | -13.655 | 22.5719 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | 0.002 | -4.253E-05 | -3.644E-07 | -7.35E-09 | -1.898E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31.41 | mm | 0.126 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
