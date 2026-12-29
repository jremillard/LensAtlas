# Microscope objective, 7 elements, 24.188 mm, NA 0.26

- lens: US11808930B2/table-1
- source: US11808930B2
- example: Table 1
- type: microscope objective
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 24.188
- numerical_aperture: 0.26
- wavelength_um: 0.5876
- reading: AI

## Description

A microscope objective by ASML Netherlands B.V. from the patent "Optical objective lens". It has 7
elements with spherical surfaces only. The focal length is 24.188 mm, the numerical aperture on the
side of the specimen 0.26.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent. The light comes from the side of the image and is
  focused on the specimen.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: 2 × focal length × numerical aperture = 12.599.
- Field: image heights up to 1.2.
- Image plane: the last thickness is calculated, the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.284 | 4.8 | 1.689 / 31.185 | element 1 |
| 2 | 25.845 | 5 | 1.923 / 18.895 | element 2 |
| 3 | 503.91 | 6.302 | air |  |
| 4 | -75 | 5 | 1.854 / 40.599 | element 3 |
| 5 | 47.877 | 8 | 1.713 / 53.939 | element 4 |
| 6 | -29.419 | 8.139 | air |  |
| 7 | 79.625 | 8 | 1.594 / 67.327 | element 5 |
| 8 | -24.927 | 4.3 | 1.755 / 27.546 | element 6 |
| 9 | -98.282 | 1 | air |  |
| 10 | 32.856 | 8.69 | 1.729 / 54.669 | element 7 |
| 11 | 212.344 | 35.77408 | air | to the paraxial focus |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 24.188 | mm | 0.0968 | printed | table or the text next to it |
| fg1 | focal length of the lens group of surfaces 1 to 3 |  | -35.794 | mm | 0.286 | printed | text or table |
| fg2 | focal length of the lens group of surfaces 4 to 11 |  | 26.949 | mm | 0.216 | printed | text or table |
| fg3 | focal length of the lens group of surfaces 4 to 6 |  | 81.474 | mm | 0.652 | printed | text or table |
| fg4 | focal length of the lens group of surfaces 7 to 9 |  | 121.079 | mm | 0.969 | printed | text or table |
| fg5 | focal length of the lens group of surfaces 10 to 11 |  | 51.385 | mm | 0.411 | printed | text or table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length of the first group is printed without a sign. The group is negative.
- **Doubtful value** `fg4` (calculated 116.09): The table itself gives 116.09, 4.12% from the
  printed value. The indices are printed with three decimals only.
- **Doubtful value** `fg5` (calculated 52.254): The table itself gives 52.254, 1.69% from the
  printed value. The indices are printed with three decimals only.
- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the patent prints a field of view of at least 2.4.
