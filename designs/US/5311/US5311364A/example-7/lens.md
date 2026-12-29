# Reproduction lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-7
- source: US5311364A
- example: Example 7, in text.md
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

- Object at a distance of 410.842 from surface 1.
- Stop: 5.253 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.034 | 7.255 | 1.816 / 46.62 | element 1 |
| 2 | 89.434 | 2.783 | 1.84666 / 23.89 | element 2 |
| 3 | 39.449 | 0.1 | air |  |
| 4 | 16.709 | 2.643 | 1.84666 / 23.89 | element 3, asphere |
| 5 | 10.994 | 10.506 | air |  |
| 6 | -8.738 | 2.115 | 1.84666 / 23.89 | element 4 |
| 7 | -11.2 | 0.1 | air |  |
| 8 | -98.291 | 1.8 | 1.84666 / 23.89 | element 5 |
| 9 | 135.829 | 4.923 | 1.816 / 46.62 | element 6 |
| 10 | -20.497 | 27.18 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | 1.12369 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.078338 | -5.54583E-06 | -5.49609E-09 | -1.17432E-10 | -2.28246E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | lens table of Example 7 in text.md |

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
