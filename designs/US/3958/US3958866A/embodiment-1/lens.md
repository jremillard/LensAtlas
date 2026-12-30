# Symmetric copying lens with seven lenses, F/4.5

- lens: US3958866A/embodiment-1
- source: US3958866A
- example: Embodiment 1, in text.md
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
- Stop: 1.53 behind surface 7, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.077 | 5.16 | 1.7859 / 44.2 |  |
| 2 | 146.415 | 3.55 | air |  |
| 3 | 165.149 | 2.3 | 1.6727 / 32.1 |  |
| 4 | 21.543 | 2.42 | air |  |
| 5 | 32.091 | 2.86 | 1.72 / 42.1 |  |
| 6 | 47.368 | 2.91 | air |  |
| 7 | 407.04 | 3.06 | 1.5317 / 48.9 |  |
| 8 | -407.04 | 2.91 | air |  |
| 9 | -47.368 | 2.86 | 1.72 / 42.1 |  |
| 10 | -32.091 | 2.42 | air |  |
| 11 | -21.543 | 2.3 | 1.6727 / 32.1 |  |
| 12 | -165.149 | 3.55 | air |  |
| 13 | -146.415 | 5.16 | 1.7859 / 44.2 |  |
| 14 | -30.077 | 77.68568 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.2 | printed | header of the table |
| f2 | focal length of surfaces 3 to 4 |  | -37.1 | mm | 0.2 | printed | f_2 |
| f4 | focal length of surfaces 7 to 8 |  | 383.2 | mm | 1 | printed | f_4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent says that the stop is in the center of the lens in the middle. It prints only the angle
  and the F-number for a far object.
- The table was read by an AI from the text of the patent and traced before it was taken.
