# Infrared zoom telescope for thermal cameras, 3.5x to 20x, fourteen lenses

- lens: US4679891A/example-7
- source: US4679891A
- example: Example VII, in text.md
- type: infrared telescope
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- wavelength_um: 10.0
- reading: AI

## Description

A telescope that is put in front of a thermal camera with a scanner. Parallel infrared light goes in
and a narrower parallel beam comes out. It stays sharp when the temperature changes: the lens
materials in the front group are chosen so that their changes cancel. Two groups move for the zoom.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive indices are at 10 um and 20 degrees C, as printed.

## System

- Object at infinity.
- Stop: 23.114 behind surface 28, as printed in the patent. It is the exit pupil.
- Aperture: see the table.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | angular magnification | d8 | d12 | d14 | entrance pupil diameter | half field (deg) |
|---|---|---|---|---|---|---|
| 1 | 3.5 | 48.414 | 102.238 | 8.795 | 38.85 | 11.7 |
| 2 | 9 | 71.37 | 53.489 | 34.588 | 99.9 | 4.62 |
| 3 | 14.5 | 77.606 | 24.891 | 56.949 | 160.9 | 2.87 |
| 4 | 20 | 81.277 | 3.809 | 74.361 | 222 | 2.08 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 301.648 | 8.614 | 4.00324 | germanium |
| 2 | 230.789 | 1.554 | air |  |
| 3 | 238.637 | 36.292 | 2.40655 | zinc selenide |
| 4 | infinity | 1.378 | air |  |
| 5 | 119.465 | 33.812 | 2.40655 | zinc selenide |
| 6 | 342.018 | 1.031 | air |  |
| 7 | 346.72 | 5.409 | 2.20020 | zinc sulphide |
| 8 | 97.445 | d8 | air |  |
| 9 | -572.42 | 3.292 | 2.40655 | zinc selenide |
| 10 | 116.609 | 9.035 | air |  |
| 11 | -1129.742 | 3.81 | 4.00324 | germanium |
| 12 | 359.743 | d12 | air |  |
| 13 | 138.964 | 6.096 | 4.00324 | germanium |
| 14 | 306.834 | d14 | air |  |
| 15 | -605.122 | 4.572 | 4.00324 | germanium |
| 16 | 192.726 | 1.016 | air |  |
| 17 | 90.191 | 11.842 | 2.40655 | zinc selenide |
| 18 | -188.912 | 1.016 | air |  |
| 19 | 52.599 | 9.652 | 2.40655 | zinc selenide |
| 20 | 182.777 | 5.748 | air |  |
| 21 | -147.904 | 4.826 | 2.20020 | zinc sulphide |
| 22 | 58.383 | 79.007 | air |  |
| 23 | -63.259 | 5.444 | 4.00324 | germanium |
| 24 | -56.014 | 1.016 | air |  |
| 25 | 112.896 | 4.445 | 4.00324 | germanium |
| 26 | 228.615 | 1.016 | air |  |
| 27 | 33.438 | 4.953 | 4.00324 | germanium |
| 28 | 35.308 | 23.114 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the exit pupil 23.114 mm behind the last surface | 3.5 |  | 0.035 | printed | table of the variable air gaps |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the exit pupil 23.114 mm behind the last surface | 9 |  | 0.09 | printed | table of the variable air gaps |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the exit pupil 23.114 mm behind the last surface | 14.5 |  | 0.145 | printed | table of the variable air gaps |
| gamma_4 | angular magnification, absolute value | position 4, small angles, seen from the exit pupil 23.114 mm behind the last surface | 20 |  | 0.2 | printed | table of the variable air gaps |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- There is no image: the light leaves parallel, the calculated convergence at the four positions is
  -0.09, -2.33, -4.26, -3.77 dioptres (negative: as from an object in front of the eye). A shift of
  one zoom group by a few hundredths of a millimeter would bring them to zero.
- Wrong element number: the lens with the radii R19 and R20 is called 59 in the table, 56 in the
  text.
- The printed field of 72 degrees is the full angle at the exit pupil. The half field on the side of
  the scene is calculated with the printed magnification.
- The entrance pupil is the printed magnification times the printed exit pupil of 11.1 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
