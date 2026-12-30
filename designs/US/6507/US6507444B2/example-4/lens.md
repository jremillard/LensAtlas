# Reproduction lens, 5 elements, 28.61 mm, f/3.5

- lens: US6507444B2/example-4
- source: US6507444B2
- example: Example 4, in text.md
- type: reproduction lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 28.61
- f_number: 3.5
- half_field_deg: 28.85
- magnification: -0.1653
- wavelength_um: 0.5876
- reading: program

## Description

A reproduction lens by Canon Kabushiki Kaisha from the patent "Imaging lens and image reading
apparatus using it". It has 5 elements and 2 aspheric surfaces. The focal length is 28.61 mm at
f/3.5, with a half field of 28.85 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 199.362 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.85 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.811 | 2.47 | 1.697 / 55.5 | element 1 |
| 2 | 15.585 | 1.39 | air |  |
| 3 | -37.827 | 2.34 | 1.689 / 31.1 | element 2 |
| 4 | 52.488 | 0.89 | air |  |
| 5 | infinity | 0.33 | air | stop |
| 6 | 18.157 | 6.96 | 1.788 / 47.4 | element 3 |
| 7 | -20.463 | 0.71 | air |  |
| 8 | -11.608 | 2.76 | 1.847 / 23.8 | element 4 |
| 9 | -16.636 | 3.89 | air |  |
| 10 | -10.263 | 2.13 | 1.603 / 38 | element 5, asphere |
| 11 | -16.271 | 18.0644 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0.019 | 2.822E-05 | -1.898E-07 | -1.436E-09 | 0 |
| 11 | 0.038 | -5.314E-05 | 6.442E-07 | -4.289E-09 | 1.971E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 28.61 | mm | 0.114 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1653, like the distance of the
  image.
