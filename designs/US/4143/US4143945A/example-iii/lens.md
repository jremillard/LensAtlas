# Wide-angle lens for single-lens reflex cameras, f = 100 mm, F/2.8, half field 37.5 degrees

- lens: US4143945A/example-iii
- source: US4143945A
- example: Example III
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
| 1 | 105.26 | 4.56 | 1.49782 / 66.8 |  |
| 2 | 87.94 | 5.47 | air |  |
| 3 | 124.03 | 9.44 | 1.67790 / 50.7 |  |
| 4 | 635.67 | 0.35 | air |  |
| 5 | 192.45 | 5.23 | 1.62041 / 60.3 |  |
| 6 | 33.68 | 33.16 | air |  |
| 7 | 91.39 | 24.42 | 1.80440 / 39.6 |  |
| 8 | -156.37 | 12.95 | air |  |
| 9 | -168.91 | 4.21 | 1.84666 / 23.9 |  |
| 10 | 105.22 | 4.88 | air |  |
| 11 | -265.24 | 10.28 | 1.61800 / 63.4 |  |
| 12 | -55.36 | 0.88 | air |  |
| 13 | -305.26 | 8.49 | 1.61800 / 63.4 |  |
| 14 | -86.84 | 129.2598 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | heading of the table |
| bf | back focal length |  | 129.28 | mm | 0.517 | printed | below the table |
| front_1_to_3 | focal length of the lenses 1 to 3 |  | -93.37 | mm | 0.373 | printed | below the table |
| front_1_to_4 | focal length of the lenses 1 to 4 |  | 136.44 | mm | 0.546 | printed | below the table |
| front_1_to_5 | focal length of the lenses 1 to 5 |  | -121.66 | mm | 0.487 | printed | below the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The place of the stop is not in the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
