# Camera lens, 4 elements, 3000 mm

- lens: US6134054A/embodiment-4
- source: US6134054A
- example: Embodiment 4, in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3000
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Monochromatic image forming
optical system and monochromatic filtering optical system". It has 4 elements with spherical
surfaces only. The focal length is 3000 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1070 | 25 | 1.51633 / 64.1 | element 1 |
| 2 | -643.674 | 2 | air |  |
| 3 | -647.7 | 21 | 1.62004 / 36.3 | element 2 |
| 4 | -2717.914 | 1615.07 | air |  |
| 5 | infinity | 1.5 | 1.51633 / 64.1 | element 3 |
| 6 | 82.61 | 10 | air |  |
| 7 | infinity | 20 | 1.51633 / 64.1 |  |
| 8 | infinity | 10 | air |  |
| 9 | 250 | 4 | 1.51633 / 64.1 | element 4 |
| 10 | -311.754 | 257.660486 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3000 | mm | 12 | printed | lens table of Embodiment 4 in text.md |
| bf | paraxial focus from the last surface of the table |  | 259.46 | mm | 1.5 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful values:** a ray tracer gives other values than these: `bf` (calculated 257.66). The
  patent means something else, or the number was misread.
