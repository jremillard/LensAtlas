# Projection television lens with a thin correction lens, 6 lenses, f = 104.8 mm

- lens: US4900139A/table-7
- source: US4900139A
- example: Table VII, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- f_number: 1.2
- half_field_deg: 28.0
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
- Stop: 9.9 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d10 |
|---|---|---|
| 1 | 104.8 | 36.4 |
| 2 | 105.7 | 35.55 |
| 3 | 103.6 | 37.3 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 90.401 | 17 | 1.491 / 57.2 | asphere |
| 2 | 551.71 | 15.937 | air | asphere |
| 3 | -148.32 | 6 | 1.62 / 36.4 |  |
| 4 | 100.99 | 0.3 | air |  |
| 5 | 102.822 | 30 | 1.517 / 64.2 |  |
| 6 | -134.365 | 0.2 | air |  |
| 7 | 85.085 | 24.5 | 1.517 / 64.2 |  |
| 8 | -309.659 | 25.369 | air |  |
| 9 | -155.451 | 9 | 1.491 / 57.2 | asphere |
| 10 | -112.107 | d10 | air | asphere |
| 11 | -57.391 | 4 | 1.62 / 36.4 |  |
| 12 | infinity | 3.285598 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 1.326 | -2.355E-07 | -1.505E-10 | 7.536E-14 | -3.857E-17 | 9.174E-21 | -1.059E-24 |
| 2 | 0 | 1.469E-07 | -1.695E-11 | 3.153E-14 | 5.873E-18 | -7.355E-21 | 1.92E-24 |
| 9 | 0 | 2.639E-07 | 4.973E-10 | -8.879E-14 | 4.487E-17 | -1.095E-20 | -1.734E-24 |
| 10 | 0 | 8.827E-07 | 4.826E-10 | 6.637E-15 | -8.763E-18 | 2.104E-20 | -6.838E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 104.8 | mm | 0.419 | printed | Table VII in text.md |
| f_2 | focal length, position 2 | 2 | 105.7 | mm | 0.423 | printed | Table VII in text.md |
| f_3 | focal length, position 3 | 3 | 103.6 | mm | 0.414 | printed | Table VII in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The Abbe number of the first lens is printed as 5.72. It is the usual acrylic with 57.2.
- The conic constant 1.326 is printed without a visible column. A ray trace shows that it belongs to
  surface 1.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 104.4 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
