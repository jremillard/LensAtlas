# Projection television lens with a thin correction lens, 6 lenses, f = 67.94 mm

- lens: US4900139A/table-4
- source: US4900139A
- example: Table IV, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- f_number: 1.0
- half_field_deg: 29.0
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
- Stop: 11.25 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 29 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d10 |
|---|---|---|
| 1 | 67.94 | 29.55 |
| 2 | 67.46 | 29.96 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.117 | 10 | 1.491 / 57.2 | asphere |
| 2 | 454.508 | 7.933 | air |  |
| 3 | -88.724 | 6 | 1.62 / 36.3 |  |
| 4 | 88.724 | 2.29 | air |  |
| 5 | 133.595 | 15 | 1.517 / 64.2 |  |
| 6 | -81.13 | 0.1 | air |  |
| 7 | 52.655 | 20 | 1.517 / 64.2 |  |
| 8 | -145.278 | 11.189 | air |  |
| 9 | -81.119 | 6 | 1.491 / 57.2 | asphere |
| 10 | -65.972 | d10 | air | asphere |
| 11 | -35.209 | 3.2 | 1.62 / 36.3 |  |
| 12 | -125 | 7.53 | 1.41 / 60 |  |
| 13 | infinity | -2.3007 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.326 | -1.074E-06 | -1.105E-09 | 8.36E-13 | -1.195E-15 | 6.78E-19 | -2.118E-22 |
| 9 | 0 | 1.299E-06 | 1.361E-09 | 1.851E-12 | 6.225E-16 | -3.643E-18 | 1.561E-21 |
| 10 | 0 | 2.701E-06 | 2.393E-09 | 1.398E-12 | 9.554E-16 | -2.834E-18 | 1.139E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 67.94 | mm | 0.272 | printed | Table IV in text.md |
| f_2 | focal length, position 2 | 2 | 67.46 | mm | 0.27 | printed | Table IV in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- No conic constant is printed in Table IV. The sister lenses of Tables VII and VIII have 1.326 on
  surface 1. Without it, the light at the edge of the lens misses the focus; with it, all rays meet
  within a few mm. So 1.326 is used.
- The table itself has the distance d10 = 29.963 for the focal length 67.5 mm.
- The three terms in r^14 are spread over two lines of the table. They are given to the surfaces in
  the order 1, 9, 10.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 67.92 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
