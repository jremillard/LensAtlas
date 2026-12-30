# Reproduction lens, 5 elements, 31 mm, f/5

- lens: US6507444B2/example-6
- source: US6507444B2
- example: Example 6, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 31
- f_number: 5
- half_field_deg: 29.65
- magnification: -0.189
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 5 elements and one aspheric surface. The focal length is 31 mm at f/5,
with a half field of 29.65 degrees.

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
- Half field: 29.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.079 | 2.89 | 1.729 / 54.7 | element 1 |
| 2 | 18.964 | 0.77 | air |  |
| 3 | -54.855 | 1.8 | 1.785 / 26.3 | element 2 |
| 4 | 50.721 | 1.1 | air |  |
| 5 | infinity | 0.32 | air | stop |
| 6 | 23.565 | 6.06 | 1.788 / 47.4 | element 3 |
| 7 | -28.169 | 0.55 | air |  |
| 8 | -13.751 | 3.62 | 1.762 / 26.5 | element 4 |
| 9 | -12.906 | 2.76 | air | asphere |
| 10 | -8.564 | 1.81 | 1.689 / 31.1 | element 5 |
| 11 | -18.688 | 21.1802 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0.052 | 1.393E-05 | -1.81E-07 | 4.361E-09 | -4.813E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 31 | mm | 0.124 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.189, like the distance of the
  image.
