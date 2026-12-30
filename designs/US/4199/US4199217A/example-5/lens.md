# Infrared telescope, example 5, 15 times, 3 to 5.5 µm

- lens: US4199217A/example-5
- source: US4199217A
- example: Example 5 in text.md
- type: infrared telescope
- elements: 4
- surfaces: sphere
- materials: constant index
- configurations: 1
- object: infinity
- wavelength_um: 4.0
- reading: AI

## Description

An afocal telescope for heat radiation of 3 to 5.5 micrometers by Pilkington. It makes the beam 15
times narrower for a scanning mirror that stands in the exit pupil behind it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 4 µm. The patent names the materials only.

## System

- Object at infinity.
- Stop: 31.4 behind surface 4, as printed in the patent.
- Entrance pupil diameter 150.
- Half field: 2.2 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 290.577 | 14.071 | 3.4255 | element 1, silicon |
| 2 | 436.038 | 45.357 | air |  |
| 3 | -610.068 | 10.318 | 1.6673 | element 2, magnesium oxide |
| 4 | -765.398 | 302.167 | air |  |
| 5 | -30.7293 | 15.447 | 3.4255 | element 3, silicon |
| 6 | -38.3368 | 14.586 | air |  |
| 7 | 56.7623 | 7.504 | 3.4255 | element 4, silicon |
| 8 | 144.445 | 27 | air | to the exit pupil |

Materials are indexes at 4 µm: 3.4255 for silicon, 1.6673 for magnesium oxide.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 15 |  | 0.06 | printed | Example 5 and text |
| length | overall length, surface 1 to the last surface |  | 409.45 | mm | 0.03 | printed | Example 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the distance of the exit pupil, nominally 27 mm behind the last surface.
- The exit pupil has a diameter of 10 mm and the field behind the telescope is 60 degrees, as
  printed. The entrance pupil and the half field in front follow from them and the magnification of
  15.
- With the usual indexes of the materials the magnification is 14.987 (printed 15), and the light
  leaves with -0.0 dioptres.
- The table was read by an AI from the text of the patent and traced before it was taken.
