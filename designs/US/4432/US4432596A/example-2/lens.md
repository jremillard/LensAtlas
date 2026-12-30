# Infrared telescope, 6 elements, 4.6x

- lens: US4432596A/example-2
- source: US4432596A
- example: Example 2 in text.md
- type: infrared telescope
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.6
- reading: AI

## Description

A telescope for heat cameras by Barr and Stroud (Pilkington). Parallel light goes in and comes out,
and the exit pupil lies on the scanner behind it. All six lenses are of germanium. The eyepiece is
that of Example 1, so that both can be used in one device with two magnifications.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10.6 µm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 46.
- Half field: 7.83 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70.848 | 3.765 | 4.00119 | element 1 |
| 2 | 58.69 | 2.54 | air |  |
| 3 | 68.927 | 5.5883 | 4.00119 | element 2 |
| 4 | 98.8331 | 81.4045 | air |  |
| 5 | 372.363 | 6.35 | 4.00119 | element 3 |
| 6 | -6680.6943 | 38.1 | air |  |
| 7 | -44.718 | 6.8 | 4.00119 | element 4 |
| 8 | -89.5669 | 2.54 | air |  |
| 9 | -44.3003 | 12.2 | 4.00119 | element 5 |
| 10 | -36.7068 | 0.25 | air |  |
| 11 | 28.0132 | 4.5 | 4.00119 | element 6 |
| 12 | 30.4512 | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 4.6 |  | 0.092 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed magnification is called nominal. The table gives 4.68 times, and the light leaves
  parallel within 0.6 dioptres.
- The index of germanium is printed in the text behind the examples: 4.00119 at 10.6 µm.
- Stop: the exit pupil lies behind the last lens. Its distance is not printed.
- The patent prints an exit pupil of 10 mm (nominal) and a field of ± 36 degrees on the side of the
  scanner. Here both are given for the front side, with the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
