# Projection television lens with a thin correction lens, 6 lenses, f = 105 mm

- lens: US4900139A/table-6
- source: US4900139A
- example: Table VI, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- f_number: 1.0
- half_field_deg: 30.0
- wavelength_um: 0.5876
- reading: AI

## Description

A fast lens for a projection television, by U.S. Precision Lens. It throws the picture of a small,
very bright picture tube onto a large screen; a set has three of them, for red, green and blue. Most
lenses are plastic with aspheric surfaces. One strong glass lens carries most of the power, so that
warmth hardly shifts the focus. The table runs from the screen to the tube.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 6.5 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d10 |
|---|---|---|
| 1 | 105 | 40.52 |
| 2 | 106.3 | 39.53 |
| 3 | 107.2 | 38.83 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.851 | 16 | 1.491 / 57.2 | asphere |
| 2 | 452.287 | 15.205 | air | asphere |
| 3 | -141.472 | 5 | 1.62 / 36.3 |  |
| 4 | 111.221 | 1.2 | air |  |
| 5 | 113.348 | 32.5 | 1.517 / 64.2 |  |
| 6 | -113.348 | 0.2 | air |  |
| 7 | 84.35 | 25 | 1.517 / 64.2 |  |
| 8 | -1933.295 | 21.747 | air |  |
| 9 | -205.505 | 9 | 1.491 / 57.2 | asphere |
| 10 | -112.793 | d10 | air | asphere |
| 11 | -57.034 | 5.5 | 1.62 / 36.3 |  |
| 12 | infinity | 3.365078 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.326 | -1.719E-07 | -2.179E-10 | 1.418E-13 | -6.286E-17 | 1.324E-20 | -9.909E-25 |
| 2 | 0 | 2.117E-07 | -4.171E-11 | 4.646E-14 | 1.583E-17 | -1.45E-20 | 3.482E-24 |
| 9 | 0 | 2.25E-07 | 4.005E-10 | -3.712E-14 | 6.671E-17 | -1.314E-20 | -1.611E-24 |
| 10 | 0 | 7.114E-07 | 4.129E-10 | 6.262E-15 | 1.164E-17 | 3.025E-20 | -9.399E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 105 | mm | 0.42 | printed | Table VI in text.md |
| f_2 | focal length, position 2 | 2 | 106.3 | mm | 0.425 | printed | Table VI in text.md |
| f_3 | focal length, position 3 | 3 | 107.2 | mm | 0.429 | printed | Table VI in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- No conic constant is printed in Table VI. The sister lenses of Tables VII and VIII have 1.326 on
  surface 1. Without it, the light at the edge of the lens misses the focus by many centimeters;
  with it, all rays meet within a few mm. So 1.326 is used.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 105 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
