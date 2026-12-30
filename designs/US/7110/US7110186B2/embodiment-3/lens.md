# Zoom lens, 10 elements, 4.4 to 12.45 mm, f/3.56 to 4.93

- lens: US7110186B2/embodiment-3
- source: US7110186B2
- example: Embodiment 3, tables 7 to 9 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.4 to 12.45
- f_number: 3.56 to 4.93
- half_field_deg: 42.27 to 16.5
- wavelength_um: 0.5461
- reading: AI

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens, and an imaging apparatus using such zoom
lens". It has 10 elements and 4 aspheric surfaces. The focal length is 4.4 to 12.45 mm at f/3.56 to
4.93, with a half field of 42.27 to 16.5 degrees. The table gives 3 positions.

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
| 1 | 4.4 | 3.56 | 42.27 | 0.75 | 4.966 | 8.246 | 1 | 0.99 |
| 2 | 7.4 | 3.93 | 26.89 | 3.536 | 2.18 | 5.123 | 4.123 | 0.99 |
| 3 | 12.45 | 4.93 | 16.5 | 5.216 | 0.5 | 1.5 | 7.746 | 0.99 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.626 | 0.9 | 1.93323 / 20.7 | element 1 |
| 2 | 7.97 | 3.913 | air |  |
| 3 | infinity | 12 | 1.83962 / 42.8 | plate |
| 4 | infinity | 0.2 | air |  |
| 5 | 18.475 | 2.467 | 1.77173 / 49 | element 2, asphere |
| 6 | -16.163 | d6 | air | asphere |
| 7 | 17.109 | 0.5 | 1.88815 / 40.6 | element 3 |
| 8 | 5.654 | 1.275 | air |  |
| 9 | -8.111 | 0.45 | 1.70559 / 40.9 | element 4 |
| 10 | 5.626 | 1.041 | 1.93323 / 20.7 | element 5 |
| 11 | 17.256 | d11 | air |  |
| 12 | 12.978 | 1.288 | 1.81081 / 40.5 | element 6, asphere |
| 13 | -34.489 | 1 | air |  |
| 14 | infinity | d14 | air | stop |
| 15 | 14.072 | 3.077 | 1.58547 / 59.2 | element 7, asphere |
| 16 | -4.843 | 0.6 | 1.85505 / 23.6 | element 8 |
| 17 | -8.763 | d17 | air |  |
| 18 | 15.203 | 0.5 | 1.83932 / 44.3 | element 9 |
| 19 | 4.98 | 2.538 | 1.48914 / 70.2 | element 10 |
| 20 | -100 | 5.492 | air |  |
| 21 | infinity | 1 | 1.51872 / 64 | plate |
| 22 | infinity | 1.12 | air |  |
| 23 | infinity | 0.5 | 1.51872 / 64 | plate |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.60836E-04 | 8.58892E-06 | -3.03811E-07 | 6.19147E-09 |
| 6 | 0 | -6.1902E-05 | 9.92205E-06 | -3.7607E-07 | 7.36266E-09 |
| 12 | 0 | -2.52116E-04 | -9.83812E-06 | 3.15849E-06 | -4.53587E-07 |
| 15 | 0 | -1.0466E-04 | 9.48091E-06 | -4.98136E-07 | 3.14417E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.4 | mm | 0.0176 | printed | Embodiment 3, tables 7 to 9 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 0.99 | mm | 0.0264 | printed | Embodiment 3, tables 7 to 9 in text.md |
| f_2 | focal length | position 2 | 7.4 | mm | 0.0296 | printed | Embodiment 3, tables 7 to 9 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 0.99 | mm | 0.0444 | printed | Embodiment 3, tables 7 to 9 in text.md |
| f_3 | focal length | position 3 | 12.45 | mm | 0.0498 | printed | Embodiment 3, tables 7 to 9 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 0.99 | mm | 0.0747 | printed | Embodiment 3, tables 7 to 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A right-angle prism (surfaces 3 and 4) folds the path; it is unfolded here to a plate.
- Surface 13 is marked as aspheric, but the patent prints no numbers for it.
- The index of the lens L9 (surface 18) is printed 1.81986 in all three embodiments. It is taken as
  1.83932, a glass with 1.83400 at the d line: with it all nine focal lengths agree with the print
  within 0.1 %, with the printed one they are 2.5 to 3.5 % short. The printed Abbe number 44.3 is
  kept; the glass has about 37.
- The table was read by an AI from the text of the patent and traced before it was taken.
