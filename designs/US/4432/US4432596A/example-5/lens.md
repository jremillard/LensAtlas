# Infrared telescope, 5 elements, 9.7x

- lens: US4432596A/example-5
- source: US4432596A
- example: Example 5 in text.md
- type: infrared telescope
- elements: 5
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.6
- reading: AI

## Description

A telescope for heat cameras by Barr and Stroud (Pilkington). Parallel light goes in and comes out,
and the exit pupil lies on the scanner behind it. All five lenses are of germanium.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10.6 µm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 97.
- Half field: 3.71 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 163.93456 | 8.8545 | 4.00119 | element 1 |
| 2 | 218.9659 | 76.60999 | air |  |
| 3 | -137.4706 | 5.7571 | 4.00119 | element 2 |
| 4 | -145.4383 | 136.9784 | air |  |
| 5 | -45.0241 | 3.4948 | 4.00119 | element 3 |
| 6 | -57.0621 | 1.8163 | air |  |
| 7 | -42.5843 | 8.3768 | 4.00119 | element 4 |
| 8 | -37.4844 | 0.25 | air |  |
| 9 | 34.3084 | 4.3137 | 4.00119 | element 5 |
| 10 | 43.033 | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 9.7 |  | 0.194 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Claim 23 prints 3.4984 in place of 3.4948 for thickness 5. Both values give the same magnification
  within 0.01 percent.
- The printed magnification is called nominal. The table gives 9.77 times, and the light leaves
  parallel within 0.3 dioptres.
- The index of germanium is printed in the text behind the examples: 4.00119 at 10.6 µm.
- Stop: the exit pupil lies behind the last lens. Its distance is not printed.
- The patent prints an exit pupil of 10 mm (nominal) and a field of ± 36 degrees on the side of the
  scanner. Here both are given for the front side, with the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
