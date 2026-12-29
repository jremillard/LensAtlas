# Reproduction lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-59
- source: US5311364A
- example: Example 59, in text.md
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
elements and one aspheric surface. The focal length is 43 mm at f/3, with a half field of 20
degrees. It is used at a magnification of -0.1102.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 414.332 from surface 1.
- Stop: 5.12 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.178 | 4.803 | 1.72916 / 54.68 | element 1 |
| 2 | 109.538 | 1.272 | 1.78472 / 25.71 | element 2 |
| 3 | 45.59 | 0.1 | air |  |
| 4 | 15.334 | 3.85 | 1.84666 / 23.89 | element 3 |
| 5 | 10.363 | 10.239 | air |  |
| 6 | -10.178 | 3.186 | 1.74077 / 27.79 | element 4 |
| 7 | -14.274 | 0.1 | air | asphere |
| 8 | -176.476 | 1 | 1.68893 / 31.08 | element 5 |
| 9 | 77.144 | 5.171 | 1.72916 / 54.68 | element 6 |
| 10 | -22.216 | 27.846 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | 1.1096 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.000458 | 6.70937E-06 | -7.10084E-08 | 1.23191E-09 | -6.02898E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | lens table of Example 59 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.1102, like the distance of the
  image.
- Stop: the text puts the aperture stop between the third and the fourth lens, that is between
  surfaces 5 and 6.
