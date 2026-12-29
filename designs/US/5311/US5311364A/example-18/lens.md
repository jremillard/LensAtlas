# Reproduction lens, 6 elements, 43 mm, f/3

- lens: US5311364A/example-18
- source: US5311364A
- example: Example 18, in text.md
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

- Object at a distance of 411.7829 from surface 1.
- Stop: 5 behind surface 5, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.0 degrees.
- Image plane: the last thickness is calculated, the paraxial image of the object.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 19.501 | 6.805 | 1.816 / 46.6 | element 1 |
| 2 | 123.7 | 2.048 | 1.83165 / 24.3 | element 2 |
| 3 | 36.527 | 0.1 | air |  |
| 4 | 14.036 | 2.647 | 1.847 / 23.9 | element 3 |
| 5 | 10.224 | 9.999 | air |  |
| 6 | -9.439 | 2.054 | 1.847 / 23.9 | element 4 |
| 7 | -12.528 | 0.1 | air | asphere |
| 8 | -91.053 | 2.306 | 1.82348 / 24.53 | element 5 |
| 9 | 125.946 | 5.603 | 1.82035 / 45.63 | element 6 |
| 10 | -20.382 | 28.342 | air |  |
| 11 | infinity | 0.7 | 1.51633 / 64.15 |  |
| 12 | infinity | 1.117831 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -0.012493 | 5.33956E-06 | -2.71217E-08 | 7.12109E-10 | -1.01155E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 43 | mm | 0.172 | printed | lens table of Example 18 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints the magnification as m = 0.1102 without a sign, and no object distance. The
  object distance and the last thickness are calculated from it. The image is upside down, so it is
  negative here.
- Stop: the text puts it between the third and the fourth lens.
