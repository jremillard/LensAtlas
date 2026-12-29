# Reproduction lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-4
- source: US5311364A
- example: Example 4, in text.md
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

- Object at a distance of 410.508 from surface 1.
- Stop: 5.088 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.214 | 7.314 | 1.816 / 46.62 | element 1 |
| 2 | 98.753 | 2.586 | 1.84666 / 23.89 | element 2 |
| 3 | 36.199 | 0.278 | air | asphere |
| 4 | 14.491 | 2.409 | 1.84666 / 23.89 | element 3 |
| 5 | 10.364 | 10.175 | air |  |
| 6 | -8.428 | 1.928 | 1.84666 / 23.89 | element 4 |
| 7 | -10.707 | 0.28 | air |  |
| 8 | -91.808 | 2.158 | 1.84666 / 23.89 | element 5 |
| 9 | 138.815 | 5.495 | 1.816 / 46.62 | element 6 |
| 10 | -20.512 | 28.203 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | 0.135419 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.416103 | 1.45873E-06 | -9.3184E-09 | -5.30585E-11 | 9.98433E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | lens table of Example 4 in text.md |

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
