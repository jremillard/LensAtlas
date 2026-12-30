# Symmetric copying lens with seven lenses, F/4.5

- lens: US3958866A/embodiment-2
- source: US3958866A
- example: Embodiment 2, in text.md
- type: copying lens
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- f_number: 4.5
- half_field_deg: 19
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens for copying machines, built the same way on both sides of a weak lens in the middle,
which carries the stop. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 1.56 behind surface 6, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.062 | 7.17 | 1.816 / 46.84 |  |
| 2 | 61.62 | 4.1 | 1.6727 / 32.1 |  |
| 3 | 21.731 | 2.22 | air |  |
| 4 | 32.979 | 2.91 | 1.7432 / 49.37 |  |
| 5 | 48.451 | 3 | air |  |
| 6 | 659.947 | 3.12 | 1.5311 / 62.44 |  |
| 7 | -659.947 | 3 | air |  |
| 8 | -48.451 | 2.91 | 1.7432 / 49.37 |  |
| 9 | -32.979 | 2.22 | air |  |
| 10 | -21.731 | 4.1 | 1.6727 / 32.1 |  |
| 11 | -61.62 | 7.17 | 1.816 / 46.84 |  |
| 12 | -30.062 | 80.14834 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.2 | printed | header of the table |
| f2 | focal length of surfaces 2 to 3 in air |  | -52 | mm | 0.2 | printed | f_2 |
| f4 | focal length of surfaces 6 to 7 in air |  | 621.6 | mm | 1 | printed | f_4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the stop is in the center of the lens in the middle. It prints only the angle
  and the F-number for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.
