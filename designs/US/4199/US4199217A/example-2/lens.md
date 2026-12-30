# Infrared telescope, example 2, 7 times, 8 to 13 µm

- lens: US4199217A/example-2
- source: US4199217A
- example: Example 2 in text.md
- type: infrared telescope
- elements: 3
- surfaces: sphere, conic
- materials: constant index
- configurations: 1
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

An afocal telescope for heat radiation of 8 to 13 micrometers by Pilkington. It makes the beam 7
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
- Entrance pupil diameter 70.
- Half field: 4.72 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 158.899 | 8.081 | 4.0032 | element 1, germanium |
| 2 | 220.147 | 170.229 | air | conic, asphere |
| 3 | -24.4958 | 11.517 | 4.0032 | element 2, germanium |
| 4 | -30.6295 | 24.478 | air |  |
| 5 | 135.115 | 4.025 | 4.0032 | element 3, germanium |
| 6 | -555.493 | 27 | air | to the exit pupil |

Materials are indexes at 10 µm: 4.0032 for germanium.

| surface | K |
|---|---|
| 2 | 0.28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 7 |  | 0.021 | printed | Example 2 and text |
| length | overall length, surface 1 to the last surface |  | 218.33 | mm | 0.03 | printed | Example 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The last thickness is the distance of the exit pupil, nominally 27 mm behind the last surface.
- The exit pupil has a diameter of 10 mm and the field behind the telescope is 60 degrees, as
  printed. The entrance pupil and the half field in front follow from them and the magnification of
  7.
- With the usual indexes of the materials the magnification is 6.998 (printed 7), and the light
  leaves with 0.1 dioptres.
- The thickness of the first lens is missing in the table. It is the printed overall length of
  218.33 mm minus the other thicknesses.
- Surface 2 is a conic with the printed constant epsilon = 1.28. It means 1 + K here: only so does
  the light of the whole pupil leave parallel.
- The table was read by an AI from the text of the patent and traced before it was taken.
