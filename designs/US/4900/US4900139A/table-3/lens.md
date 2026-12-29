# Projection television lens with a thin correction lens, 6 lenses, f = 168 mm

- lens: US4900139A/table-3
- source: US4900139A
- example: Table III, in text.md
- type: projection lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 168.0
- f_number: 1.2
- half_field_deg: 24.0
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
- Stop: 22.5 behind surface 5, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 258.727 | 21.7 | 1.491 / 57.2 | asphere |
| 2 | -1207.846 | 47.75 | air | asphere |
| 3 | -329.768 | 7.4 | 1.673 / 32.17 |  |
| 4 | 137.72 | 0.74 | air |  |
| 5 | 142.596 | 30 | 1.589 / 61.26 |  |
| 6 | -277.752 | 0.25 | air |  |
| 7 | 133.119 | 32.4 | 1.517 / 64.2 |  |
| 8 | -253.948 | 57.49 | air |  |
| 9 | 396.343 | 10 | 1.491 / 57.2 | asphere |
| 10 | 479.403 | 31.4 | air | asphere |
| 11 | -69.734 | 4.76 | 1.491 / 57.2 |  |
| 12 | infinity | 16.27048 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -2.401E-07 | -2.852E-11 | -8.694E-16 | -1.983E-19 | 4.7E-23 | -3.071E-27 |
| 2 | 0 | -1.956E-07 | -2.302E-11 | 1.56E-15 | -6.804E-19 | 1.246E-22 | -8.422E-27 |
| 9 | 0 | 2.561E-07 | -4.838E-11 | 4.407E-16 | 2.616E-18 | 1.979E-21 | -5.595E-25 |
| 10 | 0 | 4.413E-07 | -1.366E-10 | 1.1E-13 | -6.114E-17 | 2.027E-20 | -2.456E-24 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 168 | mm | 0.672 | printed | Table III in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The prints of this maker give the refractive index at the d line, but the printed focal length is
  the one for green light (e line, 546 nm), the main color of such a tube. With the index moved to
  the e line by the Abbe number (n + 0.24 (n - 1) / V) the calculated focal length is 168.2 mm. With
  the printed indices it is a little longer, that is the difference listed here.
- The table was read by an AI from the text of the patent and traced before it was taken.
