# Infrared telescope 2.78x for an aircraft turret, relay form

- lens: US6274868B1/table-3
- source: US6274868B1
- example: Table III, Relay Afocal
- type: infrared telescope
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- half_field_deg: 6.2
- wavelength_um: 10.0
- reading: AI

## Description

A telescope for an infrared camera of the US Army. It stands in front of the common camera part and
makes the picture 2.78 times larger. The light makes a picture inside, so that the pupil is carried
to the scan mirror behind it.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- The patent names the materials only. The indexes here are the usual ones at 10 um: germanium
  4.0031, gallium arsenide 3.2778, zinc selenide 2.4065, zinc sulfide 2.2002.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Aperture: 44.45 mm diameter at the stop.
- Half field: 6.2 degrees.
- Image plane: none, the light leaves nearly parallel.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 60.96 | air | aperture stop |
| 2 | 90.4367 | 9.1034 | 4.0031 | germanium |
| 3 | 102.9548 | 19.5961 | air | asphere |
| 4 | 690.1663 | 7.62 | 4.0031 | germanium |
| 5 | 703.3214 | 191.069 | air | asphere |
| 6 | 125.0569 | 7.62 | 4.0031 | germanium |
| 7 | 569.4858 | 7.62 | air | asphere |
| 8 | 38.3921 | 7.62 | 2.4065 | ZnSe |
| 9 | 29.719 | 50.8 | air | asphere |
| 10 | infinity |  | air | exit pupil, at the scan mirror |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | -8.50409E-08 | 1.66788E-10 | -3.24111E-13 | 1.94464E-16 |
| 5 | 0 | 1.3834E-07 | -1.03735E-10 | 3.28794E-13 | -2.60724E-16 |
| 7 | 0 | 1.54822E-07 | -3.26068E-11 | 3.08884E-14 | -1.40404E-17 |
| 9 | 0 | -9.27628E-08 | 3.45126E-10 | -1.77263E-12 | 1.70321E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma | angular magnification, absolute value | small angles | 2.78 |  | 0.0695 | printed | title of the table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives inches. They are converted to mm here.
- The system is unfolded. Two flat mirrors lie between the surfaces 5 and 6.
- The exponents -04 and -02 of three aspheric terms lost their minus sign in the text ("-3.44728E
  04"), and one digit of A(1) is printed as "S". With the values used here the light leaves parallel
  to better than 0.0002 rad over the whole pupil.
- Field: the text gives a field of view of at least +-6.2 degrees on the side of the object.
- The table was read by an AI from the text of the patent and traced before it was taken.
