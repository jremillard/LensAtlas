# Infrared telescope, example 1, 4 times, 8 to 13 µm

- lens: US4199217A/example-1
- source: US4199217A
- example: Example 1 in text.md
- type: infrared telescope
- elements: 3
- surfaces: sphere, conic
- materials: constant index
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

An afocal telescope for heat radiation of 8 to 13 micrometers by Pilkington. It makes the beam 4
times narrower for a scanning mirror that stands in the exit pupil behind it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 10 µm. The patent names the materials only.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter 40.
- Half field: 8.21 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.8552 | 4.826 | 4.0032 | element 1, germanium |
| 2 | 137.62 | 100.91 | air | conic, asphere |
| 3 | -24.8452 | 13.328 | 4.0032 | element 2, germanium |
| 4 | -31.5121 | 24.425 | air |  |
| 5 | 154.94 | 4.237 | 4.0032 | element 3, germanium |
| 6 | -523.998 | 27 | air | to the exit pupil |

Materials are indexes at 10 µm: 4.0032 for germanium.

| surface | K |
|---|---|
| 2 | 0.4545 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 4 |  | 0.012 | printed | Example 1 and text |
| length | overall length, surface 1 to the last surface |  | 147.75 | mm | 0.03 | printed | Example 1 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the distance of the exit pupil, nominally 27 mm behind the last surface.
- The exit pupil has a diameter of 10 mm and the field behind the telescope is 60 degrees, as
  printed. The entrance pupil and the half field in front follow from them and the magnification of
  4.
- With the usual indexes of the materials the magnification is 3.996 (printed 4), and the light
  leaves with 0.3 dioptres.
- Surface 2 is a conic with the printed constant epsilon = 1.4545. It means 1 + K here: only so does
  the light of the whole pupil leave parallel.
- The table was read by an AI from the text of the patent and traced before it was taken.
