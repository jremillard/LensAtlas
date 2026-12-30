# Zoom lens, 10 elements, 5.15 to 14.58 mm, f/3.57 to 4.64

- lens: US7110186B2/embodiment-2
- source: US7110186B2
- example: Embodiment 2, tables 4 to 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.15 to 14.58
- f_number: 3.57 to 4.64
- half_field_deg: 37.78 to 14.2
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens, and an imaging apparatus using such zoom
lens". It has 10 elements and 4 aspheric surfaces. The focal length is 5.15 to 14.58 mm at f/3.57 to
4.64, with a half field of 37.78 to 14.2 degrees. The table gives 3 positions.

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
| 1 | 5.15 | 3.57 | 37.78 | 0.8 | 5.956 | 7.12 | 1 | 0.99 |
| 2 | 8.66 | 3.89 | 23.42 | 4.059 | 2.695 | 4.489 | 3.631 | 0.99 |
| 3 | 14.58 | 4.64 | 14.2 | 6.256 | 0.5 | 1.5 | 6.62 | 0.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.818 | 0.9 | 1.93323 / 20.7 | element 1 |
| 2 | 6.891 | 3.032 | air |  |
| 3 | infinity | 10 | 1.83962 / 42.8 | plate |
| 4 | infinity | 0.2 | air |  |
| 5 | 20.194 | 2.227 | 1.77173 / 49 | element 2, asphere |
| 6 | -14.309 | d6 | air | asphere |
| 7 | 28.146 | 0.5 | 1.88815 / 40.6 | element 3 |
| 8 | 6.851 | 1.067 | air |  |
| 9 | -10.025 | 0.45 | 1.6998 / 55.3 | element 4 |
| 10 | 6.776 | 0.996 | 1.85505 / 23.6 | element 5 |
| 11 | 23.912 | d11 | air |  |
| 12 | 11.819 | 1.349 | 1.81081 / 40.5 | element 6, asphere |
| 13 | -71.148 | 1 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 13.23 | 2.787 | 1.58547 / 59.2 | element 7, asphere |
| 16 | -5.025 | 0.6 | 1.85505 / 23.6 | element 8 |
| 17 | -9.281 | d17 | air |  |
| 18 | 19.92 | 0.5 | 1.83932 / 44.3 | element 9 |
| 19 | 4.91 | 2.279 | 1.48914 / 70.2 | element 10 |
| 20 | -400 | 6.752 | air |  |
| 21 | infinity | 1.1 | 1.51872 / 64 | plate |
| 22 | infinity | 1.12 | air |  |
| 23 | infinity | 0.5 | 1.51872 / 64 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.23023E-04 | 6.47597E-06 | -2.73536E-07 | 7.3189E-09 |
| 6 | 0 | -5.43948E-05 | 7.15252E-06 | -3.12731E-07 | 7.97487E-09 |
| 12 | 0 | -2.10634E-04 | -1.33435E-06 | 2.40134E-07 | -7.34445E-09 |
| 15 | 0 | -1.35241E-04 | 9.37743E-06 | -4.47298E-07 | 2.77759E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15 | mm | 0.0206 | printed | Embodiment 2, tables 4 to 6 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.99 | mm | 0.0309 | printed | Embodiment 2, tables 4 to 6 in text.md |
| f_2 | focal length | position 2 | 8.66 | mm | 0.0346 | printed | Embodiment 2, tables 4 to 6 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.99 | mm | 0.05196 | printed | Embodiment 2, tables 4 to 6 in text.md |
| f_3 | focal length | position 3 | 14.58 | mm | 0.0583 | printed | Embodiment 2, tables 4 to 6 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.99 | mm | 0.08748 | printed | Embodiment 2, tables 4 to 6 in text.md |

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
- The table was read by an AI from the text of the patent and traced before it was taken.
