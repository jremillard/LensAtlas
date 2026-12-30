# Copying lens, 3 elements, 3.33 mm

- lens: US4474448A/example-1
- source: US4474448A
- example: Example 1, in text.md
- type: copying lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -0.5
- focal_length_mm: 3.33
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A copying lens by Canon Kabushiki Kaisha from the patent "Focus detection device". It has 3 elements
and one aspheric surface. The focal length is 3.33 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 9.369 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.48 | 0.8 | 1.49171 / 57.4 | element 1, asphere |
| 2 | -3.5643 | 0.052 | air |  |
| 3 | -4.532 | 0.3 | 1.5835 / 30.3 | element 2 |
| 4 | 1.7362 | 0.189 | air |  |
| 5 | 4.9489 | 0.8 | 1.49171 / 57.4 | element 3 |
| 6 | -2.3138 | 3.749143 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 1 | 0 | -3.48E-02 | -2.035E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.33 | mm | 0.0133 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object distance: calculated from the printed magnification, -0.5. The patent does not print the
  distance.
- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
