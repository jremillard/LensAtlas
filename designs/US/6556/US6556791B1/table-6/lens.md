# Zoom viewfinder that shares its front lenses with an electronic camera, 0.32x to 0.71x

- lens: US6556791B1/table-6
- source: US6556791B1
- example: Example I, Table VI, in text.md
- type: viewfinder
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 6
- object: infinity
- half_field_deg: 25.94 to 11.32
- wavelength_um: 0.546
- reading: AI

## Description

The optical viewfinder of the same Kodak hybrid camera. A half-silvered mirror behind the zoom lens
sends light upwards. A field lens and a prism with curved end faces make the picture upright, and
the eyepiece shows it. The prisms are listed as plane blocks of glass, so the light path is
unfolded.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 546.1 nm (e line), the wavelength the patent calculates with, and the Abbe
  number is the printed one of the d line. The patent prints only the glass names and the numbers of
  the d line; the e-line indexes are from the Ohara and Schott catalogs, for the plastics calculated
  (Zeonex 480R is printed).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 23.
- Aperture: 4.35 mm diameter at the stop.
- Half field: see the table.
- Image plane: none, the light leaves nearly parallel. The last surface is the pupil of the eye.

| position | angular magnification | half field (deg) | B | C |
|---|---|---|---|---|
| 1 | 0.324 | 25.94 | 14.284 | 0.3 |
| 2 | 0.384 | 21.6 | 11.65 | 1.264 |
| 3 | 0.427 | 19.2 | 10.218 | 2.043 |
| 4 | 0.521 | 15.58 | 8.01 | 3.684 |
| 5 | 0.609 | 13.24 | 6.563 | 5.229 |
| 6 | 0.709 | 11.32 | 5.385 | 7.002 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.4791 | 0.75 | 1.88815 / 40.8 (S-LAH58) |  |
| 2 | 6.6466 | B | air |  |
| 3 | 13.2967 | 1.833 | 1.83945 / 42.7 (S-LAH55) |  |
| 4 | -19.1063 | C | air |  |
| 5 | infinity | 3.24 | air | diaphragm, stop |
| 6 | infinity | 5.942 | air | beam splitter, used as mirror |
| 7 | -6.21371 | 3.909 | 1.5956 / 30.9 (DOW 685) | asphere |
| 8 | -214.2158 | 2.958 | air |  |
| 9 | 23.5217 | 3.714 | 1.52692 / 56.3 (Zeonex 480R) |  |
| 10 | -14.87332 | 0.75 | air | asphere |
| 11 | infinity | 6.882 | air | field stop |
| 12 | 10.6618 | 5.579 | 1.52692 / 56.3 (Zeonex 480R) |  |
| 13 | -20.69256 | 2.004 | air | asphere |
| 14 | -12.5 | 5.772 | 1.52692 / 56.3 (Zeonex 480R) | prism, first face |
| 15 | infinity | 7.5 | 1.52692 / 56.3 (Zeonex 480R) | prism, mirror face |
| 16 | infinity | 8.253 | 1.52692 / 56.3 (Zeonex 480R) | prism, mirror face |
| 17 | infinity | 12.886 | 1.52692 / 56.3 (Zeonex 480R) | prism, mirror face |
| 18 | -9.3851 | 1.031 | air | prism, last face |
| 19 | -7.7269 | 1.5 | 1.5956 / 30.9 (DOW 685) |  |
| 20 | 40.16704 | 0.75 | air |  |
| 21 | 25.43669 | 2.666 | 1.52692 / 56.3 (Zeonex 480R) |  |
| 22 | -14.77141 | 13.92 | air |  |
| 23 | infinity |  | air | pupil of the eye, stop |

Materials are index at 546.1 nm / Abbe number of the d line. Printed glass names are kept.

| surface | K | A4 |
|---|---|---|
| 7 | 0 | -1.85786E-03 |
| 10 | 0 | -1.28563E-03 |
| 13 | 0 | 2.00858E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| gamma_1 | angular magnification, absolute value | position 1, small angles, seen from the pupil of the eye | 0.324 |  | 0.0081 | printed | Table VI, diameter of the entrance pupil divided by that of the exit pupil |
| gamma_2 | angular magnification, absolute value | position 2, small angles, seen from the pupil of the eye | 0.384 |  | 0.0096 | printed | Table VI, diameter of the entrance pupil divided by that of the exit pupil |
| gamma_3 | angular magnification, absolute value | position 3, small angles, seen from the pupil of the eye | 0.427 |  | 0.0107 | printed | Table VI, diameter of the entrance pupil divided by that of the exit pupil |
| gamma_4 | angular magnification, absolute value | position 4, small angles, seen from the pupil of the eye | 0.521 |  | 0.013 | printed | Table VI, diameter of the entrance pupil divided by that of the exit pupil |
| gamma_5 | angular magnification, absolute value | position 5, small angles, seen from the pupil of the eye | 0.609 |  | 0.0152 | printed | Table VI, diameter of the entrance pupil divided by that of the exit pupil |
| gamma_6 | angular magnification, absolute value | position 6, small angles, seen from the pupil of the eye | 0.709 |  | 0.0177 | printed | Table VI, diameter of the entrance pupil divided by that of the exit pupil |
| pupil_distance | distance of the pupil of the eye behind the last lens surface |  | 13.9 | mm | 0.0556 | printed | Table VI |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- All mirror faces are unfolded: the signs of radii and distances are the ones the light meets. The
  patent gives them against the direction of the light behind the mirror.
- The thickness of the Zeonex lens behind the mirror is printed as 3.174 in Table VI and as 3.714 in
  the list for the maker. With 3.714 the pupil of the eye lies exactly where it is printed (13.92
  mm), so it is used.
- The convergence at the eye comes out 0.3 dioptres stronger than the printed one (-0.83 to -1.07).
  It follows the printed change over the zoom range. A change of 0.1 mm in the space between the
  eyepiece lenses would explain it.
- The half field is the printed horizontal one at the entrance.
- The table was read by an AI from the text of the patent and traced before it was taken.
