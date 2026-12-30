# Infrared telescope, example 7, 15 times, 3 to 5.5 µm

- lens: US4199217A/example-7
- source: US4199217A
- example: Example 7 in text.md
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
- Stop: 31.8 behind surface 4, as printed in the patent.
- Entrance pupil diameter 150.
- Half field: 2.2 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 291.001 | 14.07 | 3.4255 | element 1, silicon |
| 2 | 434.772 | 44.743 | air |  |
| 3 | -634.923 | 10.318 | 1.6752 | element 2, sapphire |
| 4 | -735.06 | 300.638 | air |  |
| 5 | -29.5445 | 16.072 | 3.4255 | element 3, silicon |
| 6 | -37.9293 | 10.24 | air |  |
| 7 | 57.0269 | 7.504 | 3.4255 | element 4, silicon |
| 8 | 141.01 | 27 | air | to the exit pupil |

Materials are indexes at 4 µm: 3.4255 for silicon, 1.6752 for sapphire.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 15 |  | 0.06 | printed | Example 7 and text |
| length | overall length, surface 1 to the last surface |  | 403.59 | mm | 0.03 | printed | Example 7 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the distance of the exit pupil, nominally 27 mm behind the last surface.
- The exit pupil has a diameter of 10 mm and the field behind the telescope is 60 degrees, as
  printed. The entrance pupil and the half field in front follow from them and the magnification of
  15.
- With the usual indexes of the materials the magnification is 15.029 (printed 15), and the light
  leaves with -1.3 dioptres.
- The table was read by an AI from the text of the patent and traced before it was taken.
