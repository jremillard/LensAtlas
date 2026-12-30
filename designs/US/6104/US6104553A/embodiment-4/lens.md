# Wide-angle lens for a small camera, 2 plastic lenses, 4.04 mm, f/2.56

- lens: US6104553A/embodiment-4
- source: US6104553A
- example: TABLES 7 and 8 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.04
- f_number: 2.56
- half_field_deg: 31.7
- wavelength_um: 0.5461
- reading: AI

## Description

A cheap lens for an electronic camera by Fuji Photo Optical. Two plastic lenses, a negative one in
front and a positive one behind, have four aspheric surfaces. The long space behind them leaves room
for a filter.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 31.7 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.845 | 2.3 | 1.52832 / 56.3 | asphere |
| 2 | 2.23 | 3.3 | air | asphere |
| 3 | 3.59 | 3.8 | 1.49217 / 57.3 | asphere |
| 4 | -3.348 | 1 | air | asphere |
| 5 | infinity | 1.8 | 1.51825 / 63.8 | filter |
| 6 | infinity | 3.846576 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.061004E-03 | 5.417751E-08 | 4.249627E-10 | 7.096641E-13 |
| 2 | 0 | 1.80197E-03 | -1.42548E-06 | 2.89284E-10 | 6.897065E-13 |
| 3 | 0 | -1.826891E-03 | -1.74545E-07 | -5.367463E-10 | -8.809032E-13 |
| 4 | 0 | 7.137394E-03 | -3.267971E-07 | -5.511439E-10 | -8.902545E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.04 | mm | 0.04 | printed | TABLE 8 in text.md |
| bf_air | paraxial image from surface 4, without the filter | air behind surface 4 | 6.01 | mm | 0.03 | printed | TABLE 8 in text.md |
| f1_over_f | focal length of element 1 divided by that of the lens |  | -1.34 |  | 0.015 | printed | TABLE 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table gives a focal length of 4.068 mm, printed is 4.04 mm. The spaces are printed with one
  decimal only, and 0.05 mm more between the lenses changes the focal length by about 0.04 mm.
- The patent prints the back focus 6.01 mm without the filter, measured in air from surface 4. The
  table gives 6.03 mm.
- The patent uses a formula in which a sphere has K = 1. All four surfaces have K = 1 there, so K is
  0 here.
- Stop: the patent says that a stop may stand near the picture side of the second lens. Surface 4 is
  taken.
- The filter (surfaces 5 and 6) stands for a low-pass or infrared filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
