# Viewfinder of the reversed Galilean type, angular magnification 0.497

- lens: US11546493B2/example-4-observation
- source: US11546493B2
- example: Example 4, observation optical system, in text.md
- type: viewfinder
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- half_field_deg: 31
- wavelength_um: 0.5876
- reading: AI

## Description

A direct-view camera finder from the patent "Finder and imaging device" by FUJIFILM Corporation. It
has 5 lens elements. A minus group in front and a plus eyepiece make a small upright picture. The
prism between them can also show a display to the eye, see the display system of the same example.
Two lenses move to set the sight of the user.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Aperture: not given in the text. No expected value depends on it. Use 4 mm diameter at the stop,
  the pupil of the eye.
- Half field: 31 degrees.
- No image: the light leaves at +2, -1 and -4 diopters, as if from a point (minus) or toward a point
  (plus) at 0.5 m behind it; 1 m in front of the eye; 0.25 m in front of the eye. The last surface
  is the pupil of the eye.

| position | d9 | d11 |
|---|---|---|
| 1 | 2.5979 | 0.3903 |
| 2 | 1.481 | 1.5072 |
| 3 | 0.3642 | 2.6241 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -91.4527 | 1.0875 | 1.56006/62.69 | asphere |
| 2 | 17.2182 | 2.5621 | air | asphere |
| 3 | -183.5815 | 0.7 | 1.76882/51.12 |  |
| 4 | 45.9096 | 0.7364 | air |  |
| 5 | infinity | 7.645 | 1.70155/41.14 | half of the prism that joins the two light paths |
| 6 | infinity | 7.645 | 1.70155/41.14 | half of the prism that joins the two light paths |
| 7 | infinity | 0.0687 | air |  |
| 8 | -4622.88 | 0.6916 | 1.89286/20.36 |  |
| 9 | 31.7097 | d9 | air |  |
| 10 | 23.6366 | 3.906 | 1.95375/32.32 |  |
| 11 | -33.4635 | d11 | air |  |
| 12 | -28.3764 | 0.5699 | 1.63351/23.63 | asphere |
| 13 | -62.9653 | 0.3658 | air | asphere |
| 14 | infinity | 1 | 1.51680/64.20 | cover glass, plane-parallel plate |
| 15 | infinity | 17.5 | air |  |
| 16 | infinity | 0 | air | pupil of the eye, stop |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 | A17 | A18 | A19 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.2781213E-04 | 3.3916325E-08 | -6.818871E-07 | 1.5180126E-09 | -2.5461082E-09 | 7.1843071E-14 | 3.133292E-12 | -9.2571812E-14 | 7.7601042E-15 | 2.4166066E-16 | 2.8597582E-16 | 3.2632909E-17 | -4.6134365E-19 | 2.6595365E-19 | 1.9917991E-20 | 1.451303E-21 | -9.2859072E-22 |
| 2 | 0 | 1.0896181E-04 | 3.1020704E-08 | 6.3505929E-07 | -3.8006352E-09 | -3.0763775E-09 | -1.3512862E-11 | -1.8008269E-10 | 2.7227488E-13 | 3.0994857E-14 | 8.3946662E-15 | -1.0730875E-15 | 1.1024037E-16 | -4.2926324E-17 | 2.3304409E-19 | 1.7317258E-19 | 1.1068164E-21 | 1.3117029E-20 |
| 12 | 0 | 4.8899136E-04 | 0 | -6.7717564E-06 | 0 | 4.7236905E-08 | 0 | -1.4832593E-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | 0 | 5.272474E-04 | 0 | -6.6372869E-06 | 0 | 4.6529961E-08 | 0 | -1.2235504E-10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| dioptre_1 | convergence of the light behind the last surface | at the pupil of the eye, position 1 | 2 | 1/m | 0.55 | printed | tables of the observation optical system of Example 4 in text.md |
| dioptre_2 | convergence of the light behind the last surface | at the pupil of the eye, position 2 | -1 | 1/m | 0.55 | printed | tables of the observation optical system of Example 4 in text.md |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.497 |  | 0.00994 | printed | tables of the observation optical system of Example 4 in text.md |
| dioptre_3 | convergence of the light behind the last surface | at the pupil of the eye, position 3 | -4 | 1/m | 0.55 | printed | tables of the observation optical system of Example 4 in text.md |

## Printed but not compared

- The aberration curves are in the drawings, which were not looked at.

## Notes

- Position 1: the table gives 2.45 diopters, +2 is printed.
- Position 2: the table gives -0.86 diopters, -1 is printed.
- Position 3: the table gives -4.27 diopters, -4 is printed.
- Field: the ray that leaves at 15.78 degrees, half of the printed apparent field of view, comes in
  at 31.0 degrees.
- Diopters: in all examples the table gives about 2.4, -0.9 and -4.3 where +2, -1 and -4 are
  printed. The patent does not say how it counts them. The tolerance is wide for this reason.
- The table was read by an AI from the text of the patent and traced before it was taken.
