# Compact telephoto lens, f = 100 mm, F/4

- lens: US4139264A/example-2
- source: US4139264A
- example: Example 2
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 4.0
- half_field_deg: 6.2
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Asahi Optical (Pentax) for a camera. A strong positive front half and a negative
cemented pair near the film make it shorter than its focal length.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 6.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.91 | 3.53 | 1.51633 / 64.1 |  |
| 2 | 215.86 | 4.2 | air |  |
| 3 | -196.26 | 1.03 | 1.76182 / 26.6 |  |
| 4 | 90.5 | 0.05 | air |  |
| 5 | 28.36 | 3.27 | 1.51633 / 64.1 |  |
| 6 | 76.49 | 16.61 | air |  |
| 7 | 26.69 | 1.75 | 1.51633 / 64.1 |  |
| 8 | 36.87 | 14.34 | air |  |
| 9 | -14.18 | 1.44 | 1.76200 / 40.2 |  |
| 10 | 154.71 | 2.06 | 1.76182 / 26.6 |  |
| 11 | -27.07 | 31.32458 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | heading of the table |
| front_1_to_3 | focal length of the lenses 1 to 3 |  | 69 | mm | 0.276 | printed | below the table |
| front_1_to_4 | focal length of the lenses 1 to 4 |  | 55.1 | mm | 0.22 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
