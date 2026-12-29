# Projection lens for three light valves, 70.2 mm, F/3

- lens: US6473242B2/example-4
- source: US6473242B2
- example: Operational example 4 (Table 4), in text.md
- type: projection lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 70.2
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
- Stop: 11.95 behind surface 4, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.052 | 4.44 | 1.80401 / 41.98 |  |
| 2 | 428.175 | 17.2 | air |  |
| 3 | 41.253 | 2.9 | 1.75844 / 52.09 |  |
| 4 | 20.235 | 35.16 | air |  |
| 5 | -42.061 | 23.1 | 1.59446 / 68.02 |  |
| 6 | -34.892 | 11.17 | air |  |
| 7 | -304.558 | 3.95 | 1.76167 / 27.37 |  |
| 8 | 115.937 | 2.97 | air |  |
| 9 | 908.371 | 6.92 | 1.59446 / 68.02 |  |
| 10 | -82.687 | 0.8 | air |  |
| 11 | 90.233 | 9.88 | 1.59446 / 68.02 |  |
| 12 | -168.25 | 1 | air |  |
| 13 | infinity | 102.5 | 1.51872 / 63.96 | glass block that joins the colors |
| 14 | infinity | 3 | 1.51045 / 60.98 | glass plate |
| 15 | infinity | 20.07532 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 70.2 | mm | 0.14 | printed | below Table 4 |
| bf_air | back focal length without the three glass surfaces at the end |  | 90.55 | mm | 0.05 | printed | below Table 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 2: the patent prints the radius 482.175. With 428.175 the focal length is 70.21 and the
  focal distance in air 90.55 mm, both as printed; with 482.175 they are 70.78 and 89.56 mm. Two
  digits are swapped.
- F-number 3 and image height 14 mm are read from the plots ("K = 3.0", "y' = 14.0"); the text does
  not have them. The half field is the printed projection angle.
- The patent prints the focal distance in air, 90.55 mm, without the glass blocks behind the lens.
  Here the blocks of the table are in place, so the last thickness is the paraxial focus behind
  them, calculated.
- Check of the table: with the full aperture the light on the axis meets in one point with path
  differences of less than 0.1 wavelength. A wrong digit would give much more.
- The table was read by an AI from the text of the patent and traced before it was taken.
