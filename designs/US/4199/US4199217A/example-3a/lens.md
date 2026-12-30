# Infrared telescope, example 3A, 13 times, 8 to 13 µm

- lens: US4199217A/example-3a
- source: US4199217A
- example: Example 3A in text.md
- type: infrared telescope
- elements: 4
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

An afocal telescope for heat radiation of 8 to 13 micrometers by Pilkington. It makes the beam 13
times narrower for a scanning mirror that stands in the exit pupil behind it. It is one of the two
states of a telescope whose inner lenses are exchanged: a single lens for the high magnification.
Example 3 is the other state.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10 µm. The patent names the materials only.

## System

- Object at infinity.
- Stop: 78.2 behind surface 4, as printed in the patent.
- Entrance pupil diameter 130.
- Half field: 2.54 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 232.32 | 11.092 | 4.0032 | element 1, germanium |
| 2 | 347.032 | 66.271 | air |  |
| 3 | -662.447 | 7.784 | 2.4065 | element 2, zinc selenide |
| 4 | -923.191 | 165.608 | air |  |
| 5 | -27.1326 | 15.992 | 4.0032 | element 3, germanium |
| 6 | -37.4608 | 0.426 | air |  |
| 7 | 109.814 | 5.389 | 4.0032 | element 4, germanium |
| 8 | -417.132 | 27 | air | to the exit pupil |

Materials are indexes at 10 µm: 4.0032 for germanium, 2.4065 for zinc selenide.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 13 |  | 0.06 | printed | Example 3A and text |
| length | overall length, surface 1 to the last surface |  | 272.56 | mm | 0.03 | printed | Example 3A |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the distance of the exit pupil, nominally 27 mm behind the last surface.
- The exit pupil has a diameter of 10 mm and the field behind the telescope is 60 degrees, as
  printed. The entrance pupil and the half field in front follow from them and the magnification of
  13.
- With the usual indexes of the materials the magnification is 13.009 (printed 13), and the light
  leaves with 0.1 dioptres.
- The table was read by an AI from the text of the patent and traced before it was taken.
