# Collimating lens and beam expander for a surveying laser

- lens: US5978148A/table-11
- source: US5978148A
- example: Table 11 in text.md
- type: laser beam expander
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.635
- reading: AI

## Description

The whole projector of a surveying instrument that draws a level line with a turning laser beam, by
Asahi Kogaku (Pentax): the light of a red laser diode is made parallel by four lenses and widened
1.8 times by two more. The two parts correct each other for color.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 635 nm, the Abbe number at the d line.

## System

- Object at a distance of -0.0005 from surface 1.
- Stop: not given. Use surface 9. No expected value depends on it.
- Numerical aperture at the object 0.5.
- Field: not given in the text.
- Image plane: none, the light leaves parallel. The last thickness is a free choice.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.51455 / 64.1 | cover glass of the laser diode |
| 2 | infinity | 2.65 | air |  |
| 3 | -4.35 | 1.8 | 1.72623 / 54.7 | element L104 |
| 4 | -3.476 | 0.1 | air |  |
| 5 | -59.281 | 1.8 | 1.69065 / 53.2 | element L103 |
| 6 | -6.913 | 4.38 | air |  |
| 7 | 178.091 | 1.6 | 1.79856 / 25.4 | element L102 |
| 8 | 9.253 | 2.25 | 1.49566 / 81.6 | element L101 |
| 9 | -11.404 | 20 | air |  |
| 10 | -226.334 | 2.5 | 1.83925 / 23.8 | front element of the expander |
| 11 | 41.595 | 30.86 | air |  |
| 12 | 302.15 | 3.8 | 1.49566 / 81.6 | rear element of the expander |
| 13 | -42.213 | 100 | air |  |

Materials are index / Abbe number, glasses of Ohara.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_front | focal length of the front element of the expander | surfaces 10 to 11 | -41.69 | mm | 0.02 | printed | Table 14 in text.md |
| f_rear | focal length of the rear element of the expander | surfaces 12 to 13 | 74.999 | mm | 0.02 | printed | Table 14 in text.md |
| f_collimator | focal length of the collimating lens | surfaces 1 to 9 | 6 | mm | 0.01 | printed | text above Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance from the laser diode to its cover glass is not printed. -0.0005 mm is calculated so
  that the light leaves the collimating lens parallel.
- It is the lens of Table 3 and the expander of Table 4 with 20 mm between them.
- The numerical aperture of 0.50 is printed in the text for the collimating lens in general. Rays up to
  0.5 leave this lens parallel within half a minute of arc.
- The table was read by an AI from the text of the patent and traced before it was taken.
