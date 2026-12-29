# Projection television lens with a thin correction lens, 6 lenses, f = 78.25 mm

- lens: US4900139A/table-5
- source: US4900139A
- example: Table V, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- f_number: 1.0
- half_field_deg: 33.0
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
- Stop: 6.33 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d10 |
|---|---|---|
| 1 | 78.25 | 34.06 |
| 2 | 77.16 | 35.29 |
| 3 | 77.95 | 34.4 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.197 | 13 | 1.491 / 57.2 | asphere |
| 2 | -472.688 | 10.334 | air | asphere |
| 3 | -81.639 | 4 | 1.62 / 36.3 |  |
| 4 | 90.843 | 0.066 | air |  |
| 5 | 91.468 | 21.1 | 1.517 / 64.17 |  |
| 6 | -91.468 | 0.13 | air |  |
| 7 | 84.108 | 19.2 | 1.589 / 61.27 |  |
| 8 | -120.724 | 12.366 | air |  |
| 9 | -80.743 | 6.14 | 1.491 / 57.2 | asphere |
| 10 | -105.033 | d10 | air | asphere |
| 11 | -40.818 | 4 | 1.491 / 57.2 | asphere |
| 12 | -44 | 3 | 1.443 / 50 |  |
| 13 | infinity | -0.2958725 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -6.915E-07 | -3.24E-10 | -1.245E-13 | -3.111E-17 | 4.997E-20 | -2.346E-23 |
| 2 | 0 | -3.031E-07 | -1.899E-10 | 0 | 0 | 0 | 0 |
| 9 | 0 | 3.387E-06 | -1.011E-10 | -1.141E-13 | 1.345E-16 | -2.782E-19 | 9.852E-23 |
| 10 | 0 | 3.964E-06 | 4.331E-10 | -5.884E-13 | 3.546E-16 | -7.876E-20 | -6.164E-23 |
| 11 | 0 | -6.488E-06 | 1.265E-08 | 1.142E-11 | 2.181E-15 | 2.972E-18 | -1.388E-21 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length, position 1 | 1 | 78.25 | mm | 0.313 | printed | Table V in text.md |
| f_2 | focal length, position 2 | 2 | 77.16 | mm | 0.309 | printed | Table V in text.md |
| f_3 | focal length, position 3 | 3 | 77.95 | mm | 0.312 | printed | Table V in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance d10 of the second position is printed as 25.29. With 35.29 the focal length is the
  printed 77.16 mm and the image is where it is in the other positions, so 35.29 is used.
- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 78.29 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
