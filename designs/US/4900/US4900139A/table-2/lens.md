# Projection television lens with a thin correction lens, 6 lenses, f = 130.3 mm

- lens: US4900139A/table-2
- source: US4900139A
- example: Table II, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- f_number: 1.1
- half_field_deg: 23.0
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
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 23 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d8 | d10 |
|---|---|---|---|
| 1 | 130.3 | 44.87 | 39.69 |
| 2 | 135 | 48.22 | 30.09 |
| 3 | 138.2 | 51.78 | 22.12 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 195.212 | 17.3 | 1.491 / 57.2 | asphere |
| 2 | -1341.86 | 43.34 | air | asphere |
| 3 | -255.343 | 5.89 | 1.689 / 31.16 |  |
| 4 | 123.557 | 1.03 | air |  |
| 5 | 131.041 | 28.64 | 1.589 / 61.25 |  |
| 6 | -177.99 | 0.2 | air |  |
| 7 | 109.648 | 30.28 | 1.517 / 64.2 |  |
| 8 | -205.352 | d8 | air |  |
| 9 | -127.299 | 7.961 | 1.491 / 57.2 | asphere |
| 10 | -211.498 | d10 | air | asphere |
| 11 | -58.675 | 6 | 1.526 / 60.03 |  |
| 12 | -60.201 | 7 | 1.41 / 60 |  |
| 13 | infinity | -8.545684 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.078E-07 | -8.541E-11 | 4.895E-15 | -4.086E-18 | 8.618E-22 | -6.304E-26 |
| 2 | 0 | -2.154E-07 | -7.388E-11 | 8.12E-15 | -3.506E-18 | 7.248E-22 | -5.796E-26 |
| 9 | 0 | 1.118E-06 | -2.04E-10 | -1.373E-13 | 4.412E-17 | 1.932E-20 | -7.326E-24 |
| 10 | 0 | 1.483E-06 | -3.031E-10 | -8.927E-15 | -3.316E-17 | 3.663E-20 | -8.052E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 130.3 | mm | 0.521 | printed | Table II in text.md |
| f_2 | focal length, position 2 | 2 | 135 | mm | 0.54 | printed | Table II in text.md |
| f_3 | focal length, position 3 | 3 | 138.2 | mm | 0.553 | printed | Table II in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the cooling liquid between the last lens and the tube is missing in Table II. The
  1.41 of Table IV is used. The three positions then have the printed focal lengths and all the same
  distance to the tube, within 0.2 mm.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 130.3 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
