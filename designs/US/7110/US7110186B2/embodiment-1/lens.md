# Zoom lens, 10 elements, 5.66 to 16.02 mm, f/3.6 to 3.92

- lens: US7110186B2/embodiment-1
- source: US7110186B2
- example: Embodiment 1, tables 1 to 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.66 to 16.02
- f_number: 3.6 to 3.92
- half_field_deg: 35.11 to 12.97
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens, and an imaging apparatus using such zoom
lens". It has 10 elements and 4 aspheric surfaces. The focal length is 5.66 to 16.02 mm at f/3.6 to
3.92, with a half field of 35.11 to 12.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.66 | 3.6 | 35.11 | 0.8 | 5.528 | 6.522 | 1 | 0.99 |
| 2 | 9.52 | 3.92 | 21.48 | 3.765 | 2.563 | 4.142 | 3.38 | 0.99 |
| 3 | 16.02 | not given | 12.97 | 5.828 | 0.5 | 1.5 | 6.022 | 0.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.85 | 0.65 | 1.93323 / 20.7 | element 1 |
| 2 | 7.895 | 2.679 | air |  |
| 3 | infinity | 10 | 1.83962 / 42.8 | plate |
| 4 | infinity | 0.2 | air |  |
| 5 | 15.469 | 2.205 | 1.77173 / 49 | element 2, asphere |
| 6 | -17.407 | d6 | air | asphere |
| 7 | 31.101 | 0.5 | 1.88815 / 40.6 | element 3 |
| 8 | 6.777 | 1.021 | air |  |
| 9 | -8.746 | 0.45 | 1.6998 / 55.3 | element 4 |
| 10 | 6.823 | 0.954 | 1.85505 / 23.6 | element 5 |
| 11 | 22.9 | d11 | air |  |
| 12 | 12.202 | 1.347 | 1.81081 / 40.5 | element 6, asphere |
| 13 | -43.386 | 1 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 12.708 | 2.639 | 1.58547 / 59.2 | element 7, asphere |
| 16 | -5.0228 | 0.6 | 1.85505 / 23.6 | element 8 |
| 17 | -8.941 | d17 | air |  |
| 18 | 25.643 | 0.5 | 1.83932 / 44.3 | element 9 |
| 19 | 4.988 | 2.162 | 1.48914 / 70.2 | element 10 |
| 20 | -254.055 | 7.107 | air |  |
| 21 | infinity | 1 | 1.51872 / 64 | plate |
| 22 | infinity | 1.12 | air |  |
| 23 | infinity | 0.5 | 1.51872 / 64 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -9.90946E-05 | 3.56844E-06 | -1.14056E-07 | 2.05596E-09 |
| 6 | 0 | -2.46753E-05 | 4.77309E-06 | -1.72616E-07 | 3.08678E-09 |
| 12 | 0 | -2.19817E-04 | 8.64301E-07 | -7.24639E-07 | 8.86169E-08 |
| 15 | 0 | -2.1102E-04 | 9.34006E-06 | -4.27936E-07 | 2.53006E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.66 | mm | 0.0226 | printed | Embodiment 1, tables 1 to 3 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.99 | mm | 0.03396 | printed | Embodiment 1, tables 1 to 3 in text.md |
| f_2 | focal length | position 2 | 9.52 | mm | 0.0381 | printed | Embodiment 1, tables 1 to 3 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.99 | mm | 0.05712 | printed | Embodiment 1, tables 1 to 3 in text.md |
| f_3 | focal length | position 3 | 16.02 | mm | 0.0641 | printed | Embodiment 1, tables 1 to 3 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.99 | mm | 0.09612 | printed | Embodiment 1, tables 1 to 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A right-angle prism (surfaces 3 and 4) folds the path; it is unfolded here to a plate.
- The glasses of the lenses L5, L8 and L10 are printed one line too low (beside S11, S17 and S20).
  They are cemented to the lenses before them and belong to S10, S16 and S19, as the table of the
  third embodiment shows.
- The index of the lens L9 (surface 18) is printed 1.81986 in all three embodiments. It is taken as
  1.83932, a glass with 1.83400 at the d line: with it all nine focal lengths agree with the print
  within 0.1 %, with the printed one they are 2.5 to 3.5 % short. The printed Abbe number 44.3 is
  kept; the glass has about 37.
- The f-number at the longest focal length is printed 16.02, the same number as the focal length. It
  is a misprint and is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
