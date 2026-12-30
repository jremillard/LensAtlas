# Miniature camera lens, 2 elements, 6.03 mm, f/2

- lens: US5251069A/example-5
- source: US5251069A
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6.03
- f_number: 2
- half_field_deg: not given
- magnification: -0.02
- wavelength_um: 0.5461
- reading: program

## Description

A miniature camera lens by Asahi Kogaku Kogyo K.K. from the patent "Imaging lens system". It has 2
elements and 4 aspheric surfaces. The focal length is 6.03 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 309.298 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.326 | 5.88 | 1.55 / 55 | element 1, asphere |
| 2 | 12.215 | 0.5 | air | asphere |
| 3 | 3.349 | 1 | 1.55 / 55 | element 2, asphere |
| 4 | 2.968 | 1.15069 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.754667 | 1.56275E-03 | 3.78961E-05 | 0 | 0 |
| 2 | -1.25619 | -1.74198E-02 | 2.98733E-03 | 0 | 0 |
| 3 | -0.974257 | -7.55966E-02 | 1.42915E-02 | -1.67593E-04 | -6.69631E-04 |
| 4 | -8.78669 | -9.86136E-03 | -7.6581E-03 | 2.33115E-03 | -2.5626E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.03 | mm | 0.0241 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Object distance: calculated from the printed magnification, -0.02, like the distance of the image.
