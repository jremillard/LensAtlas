# Wide-angle lens for single-lens reflex cameras, f = 100 mm, F/2.8, half field 37.5 degrees

- lens: US4143945A/example-ii
- source: US4143945A
- example: Example II
- type: camera lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 2.8
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: AI

## Description

A wide-angle lens by Asahi Optical (Pentax) with a long free space behind it for the mirror of the
camera. Diverging lenses in front, collecting ones behind.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 116.22 | 4.49 | 1.65160 / 58.6 |  |
| 2 | 73.68 | 6.21 | air |  |
| 3 | 95.43 | 11.44 | 1.67790 / 50.7 |  |
| 4 | 2280.7 | 0.35 | air |  |
| 5 | 313.12 | 4.04 | 1.62041 / 60.3 |  |
| 6 | 36.24 | 28.07 | air |  |
| 7 | 85.63 | 21.96 | 1.80440 / 39.6 |  |
| 8 | -226.37 | 14.91 | air |  |
| 9 | -109.82 | 7.68 | 1.80518 / 25.4 |  |
| 10 | 120.09 | 3.96 | air |  |
| 11 | -1087.71 | 11.75 | 1.61800 / 63.4 |  |
| 12 | -51.82 | 0.35 | air |  |
| 13 | -421.05 | 8.46 | 1.64000 / 60.2 |  |
| 14 | -103.5 | 129.7271 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | heading of the table |
| bf | back focal length |  | 129.72 | mm | 0.519 | printed | below the table |
| front_1_to_3 | focal length of the lenses 1 to 3 |  | -92.77 | mm | 0.371 | printed | below the table |
| front_1_to_4 | focal length of the lenses 1 to 4 |  | 180.7 | mm | 0.723 | printed | below the table |
| front_1_to_5 | focal length of the lenses 1 to 5 |  | -91.37 | mm | 0.365 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of the last surface is printed as +103.50. With a minus sign the focal length and the
  back focus fit, so -103.50 is used.
- The place of the stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
