# Infrared telescope, example 6, 15 times, 3 to 5.5 µm

- lens: US4199217A/example-6
- source: US4199217A
- example: Example 6 in text.md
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
- Stop: 35.5 behind surface 4, as printed in the patent.
- Entrance pupil diameter 150.
- Half field: 2.2 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 274.979 | 13.341 | 3.4255 | element 1, silicon |
| 2 | 412.696 | 43.716 | air |  |
| 3 | -611.839 | 9.783 | 2.1836 | element 2, strontium titanate |
| 4 | -692.004 | 287.429 | air |  |
| 5 | -27.6715 | 15.204 | 3.4255 | element 3, silicon |
| 6 | -35.7431 | 9.459 | air |  |
| 7 | 54.2955 | 7.115 | 3.4255 | element 4, silicon |
| 8 | 133.549 | 27 | air | to the exit pupil |

Materials are indexes at 4 µm: 3.4255 for silicon, 2.1836 for strontium titanate.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 15 |  | 0.06 | printed | Example 6 and text |
| length | overall length, surface 1 to the last surface |  | 386.05 | mm | 0.03 | printed | Example 6 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the distance of the exit pupil, nominally 27 mm behind the last surface.
- The exit pupil has a diameter of 10 mm and the field behind the telescope is 60 degrees, as
  printed. The entrance pupil and the half field in front follow from them and the magnification of
  15.
- With the usual indexes of the materials the magnification is 15.012 (printed 15), and the light
  leaves with -1.0 dioptres.
- The ratio d5/R6 is printed as 0.425 without its minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
