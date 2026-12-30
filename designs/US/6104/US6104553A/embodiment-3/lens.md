# Wide-angle lens for a small camera, 2 plastic lenses, 4.18 mm, f/2

- lens: US6104553A/embodiment-3
- source: US6104553A
- example: TABLES 5 and 6 in text.md
- type: camera lens
- elements: 2
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.18
- f_number: 2.0
- half_field_deg: 31.1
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
- Half field: 31.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.252 | 4 | 1.52832 / 56.3 | asphere |
| 2 | 2.363 | 4 | air | asphere |
| 3 | 4.162 | 4 | 1.49217 / 57.3 | asphere |
| 4 | -3.603 | 1 | air | asphere |
| 5 | infinity | 1.8 | 1.51825 / 63.8 | filter |
| 6 | infinity | 4.771995 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.025054E-04 | 8.524653E-08 | 4.286111E-10 | 7.110298E-13 |
| 2 | 0 | 1.699437E-03 | -1.4291E-06 | 2.899715E-10 | 6.909234E-13 |
| 3 | 0 | -1.170617E-03 | -1.66898E-07 | -5.359315E-10 | -8.796847E-13 |
| 4 | 0 | 6.636607E-03 | -3.289664E-07 | -5.503923E-10 | -8.890365E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.18 | mm | 0.017 | printed | TABLE 6 in text.md |
| bf_air | paraxial image from surface 4, without the filter | air behind surface 4 | 6.97 | mm | 0.02 | printed | TABLE 6 in text.md |
| f1_over_f | focal length of element 1 divided by that of the lens |  | -1.27 |  | 0.015 | printed | TABLE 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the back focus 6.97 mm without the filter, measured in air from surface 4. The
  table gives 6.96 mm.
- The patent uses a formula in which a sphere has K = 1. All four surfaces have K = 1 there, so K is
  0 here.
- Stop: the patent says that a stop may stand near the picture side of the second lens. Surface 4 is
  taken.
- The filter (surfaces 5 and 6) stands for a low-pass or infrared filter.
- The table was read by an AI from the text of the patent and traced before it was taken.
