# Collimating lens for a laser diode, f 6 mm

- lens: US5978148A/table-1
- source: US5978148A
- example: Table 1 in text.md
- type: collimator lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 6
- wavelength_um: 0.635
- reading: AI

## Description

A lens that turns the light of a red laser diode into a parallel beam, for a surveying instrument
that draws a level line with a turning laser beam. By Asahi Kogaku (Pentax). Two single positive
lenses and a cemented pair; the glasses are chosen so that the beam stays sharp between -20 and +50
degrees Celsius. It works together with the beam expander of Table 2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm, the Abbe number at the d line.

## System

- Object at a distance of -0.0017 from surface 1.
- Stop: not given. Use surface 9. No expected value depends on it.
- Numerical aperture at the object 0.5.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51455 / 64.1 | cover glass of the laser diode |
| 2 | infinity | 2.73 | air |  |
| 3 | -4.624 | 1.8 | 1.72623 / 54.7 | element L104 |
| 4 | -3.519 | 0.1 | air |  |
| 5 | -75.123 | 1.8 | 1.69065 / 53.2 | element L103 |
| 6 | -7.118 | 4.38 | air |  |
| 7 | -105.19 | 1.6 | 1.83928 / 23.9 | element L102 |
| 8 | 8.483 | 2.25 | 1.61586 / 63.4 | element L101 |
| 9 | -13.31 | 100 | air |  |

Materials are index / Abbe number, glasses of Ohara.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.01 | printed | text above Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance from the laser diode to its cover glass is not printed. -0.0017 mm is calculated so
  that the light leaves the collimating lens parallel.
- The numerical aperture of 0.50 is printed in the text for the collimating lens in general. Rays up to
  0.5 leave this lens parallel within half a minute of arc.
- The table was read by an AI from the text of the patent and traced before it was taken.
