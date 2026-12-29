# Projection lens for three light valves, 75 mm, F/3

- lens: US6473242B2/example-3
- source: US6473242B2
- example: Operational example 3 (Table 3), in text.md
- type: projection lens
- elements: 8
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 75.0
- f_number: 3.0
- wavelength_um: 0.5461
- reading: AI

## Description

A lens for a projector with three light valves, by Schneider-Kreuznach. A block of glass more than
10 cm long, which joins the three colors, fits between lens and light valve. The light meets the
light valve at right angles over the whole field (telecentric). The table runs from the screen to
the light valve.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the e line (546.1 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 10.5 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 10.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.62 | 4.94 | 1.75458 / 34.71 |  |
| 2 | 188.841 | 1.98 | air |  |
| 3 | 45.808 | 3.07 | 1.760764 / 47.64 |  |
| 4 | 21.248 | 35.72 | air |  |
| 5 | -35.052 | 11.69 | 1.60899 / 43.62 |  |
| 6 | -145.12 | 0.02 | air |  |
| 7 | -143.412 | 11.37 | 1.59446 / 68.02 |  |
| 8 | -34.459 | 11.3 | air |  |
| 9 | -2860 | 5.95 | 1.76167 / 27.37 |  |
| 10 | 100.289 | 4.97 | air |  |
| 11 | 2159.83 | 6.92 | 1.59446 / 68.02 |  |
| 12 | -105.04 | 0.2 | air |  |
| 13 | 91.615 | 10.8 | 1.59446 / 68.02 |  |
| 14 | -157.292 | 1 | air |  |
| 15 | infinity | 102.5 | 1.51872 / 63.96 | glass block that joins the colors |
| 16 | infinity | 3 | 1.51045 / 60.98 | glass plate |
| 17 | infinity | 26.21146 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 75 | mm | 0.15 | printed | below Table 3 |
| bf_air | back focal length without the three glass surfaces at the end |  | 96.68 | mm | 0.05 | printed | below Table 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F-number 3 and image height 14 mm are read from the plots ("K = 3.0", "y' = 14.0"); the text does
  not have them. The half field is the printed projection angle.
- The patent prints the focal distance in air, 96.68 mm, without the glass blocks behind the lens.
  Here the blocks of the table are in place, so the last thickness is the paraxial focus behind
  them, calculated.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of about 0.2 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
