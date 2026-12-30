# Infrared telescope, 5 elements and 2 mirrors, 11.4x

- lens: US4432596A/example-1
- source: US4432596A
- example: Example 1 in text.md
- type: infrared telescope
- elements: 5
- surfaces: sphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- wavelength_um: 10.6
- reading: AI

## Description

A telescope for heat cameras by Barr and Stroud (Pilkington). Parallel light goes in and comes out,
and the exit pupil lies on the scanner behind it. Two mirrors and a lens in front of them make the
first image; a field lens and an eyepiece of three lenses follow.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at 10.6 µm.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter 114.
- Half field: 3.16 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | -138.0862 | 7.5 | 4.00119 | element 1 |
| 2 | sphere | -159.2796 | 86.9752 | air |  |
| 3 | sphere | -217.2779 | -86.9752 | mirror |  |
| 4 | sphere | -159.2796 | 83.3621 | mirror |  |
| 5 | sphere | -88.218 | 7.2 | 4.00119 | element 2 |
| 6 | sphere | -80.769 | 38.3071 | air |  |
| 7 | sphere | -44.718 | 6.8 | 4.00119 | element 3 |
| 8 | sphere | -89.5669 | 2.54 | air |  |
| 9 | sphere | -44.3003 | 12.2 | 4.00119 | element 4 |
| 10 | sphere | -36.7068 | 0.25 | air |  |
| 11 | sphere | 28.0132 | 4.5 | 4.00119 | element 5 |
| 12 | sphere | 30.4512 | 0 | air |  |

Materials are the refractive index. The patent prints no Abbe numbers.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 11.4 |  | 0.228 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed magnification is called nominal. The table gives 11.25 times, and the light leaves
  parallel within 0.4 dioptres.
- The index of germanium is printed in the text behind the examples: 4.00119 at 10.6 µm.
- Stop: the exit pupil lies behind the last lens. Its distance is not printed.
- Mirror 13 is the middle of the back face of the front lens.
- The patent prints an exit pupil of 10 mm (nominal) and a field of ± 36 degrees on the side of the
  scanner. Here both are given for the front side, with the printed magnification.
- The table was read by an AI from the text of the patent and traced before it was taken.
