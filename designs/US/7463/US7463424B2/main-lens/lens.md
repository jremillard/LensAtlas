# Zoom lens, 16 elements, 1 to 19.8, f/1.7 to f/2.7

- lens: US7463424B2/main-lens
- source: US7463424B2
- example: Main lens system, numerical values 5, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 19.8
- f_number: 1.66 to 2.69
- half_field_deg: 34.6 to 2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens for video cameras by Canon Kabushiki Kaisha from the patent "Wide converter lens and
image pickup apparatus equipped with the wide converter lens". All lengths are in units of the
shortest focal length. It has 16 elements in four groups and one aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d23 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.66 | 34.6 | 0.17 | 9.85 | 2.15 | 0.87 |
| 2 | 6.5 | not given | not given | 7.37 | 2.65 | 1.33 | 1.7 |
| 3 | 19.8 | 2.69 | 2 | 9.4 | 0.62 | 2.62 | 0.41 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 145.029 | 0.59 | 1.806100 / 33.3 | element 1 |
| 2 | 13.2 | 2.25 | 1.496999 / 81.5 | element 2 |
| 3 | -39.556 | 0.06 | air |  |
| 4 | 14.399 | 1.42 | 1.433870 / 95.1 | element 3 |
| 5 | -269.717 | 0.04 | air |  |
| 6 | 9.579 | 1.03 | 1.712995 / 53.9 | element 4 |
| 7 | 26.014 | d7 | air |  |
| 8 | 16.471 | 0.23 | 1.882997 / 40.8 | element 5 |
| 9 | 2.062 | 1.08 | air |  |
| 10 | -6.377 | 0.2 | 1.834807 / 42.7 | element 6 |
| 11 | 9.296 | 0.04 | air |  |
| 12 | 4.687 | 0.58 | 1.922860 / 18.9 | element 7 |
| 13 | -45.267 | 0.18 | 1.882997 / 40.8 | element 8 |
| 14 | 45.267 | d14 | air |  |
| 15 | infinity | 1.55 | air | stop |
| 16 | -5.755 | 0.17 | 1.834807 / 42.7 | element 9 |
| 17 | 8.801 | 0.55 | 1.805181 / 25.4 | element 10 |
| 18 | -8.801 | 0.11 | air |  |
| 19 | 4.03 | 0.97 | 1.583126 / 59.4 | element 11, asphere |
| 20 | -6.54 | 0.18 | 1.762001 / 40.1 | element 12 |
| 21 | 6.54 | 0.24 | air |  |
| 22 | 73.76 | 0.46 | 1.622992 / 58.2 | element 13 |
| 23 | -6.726 | d23 | air |  |
| 24 | 12.643 | 0.45 | 1.696797 / 55.5 | element 14 |
| 25 | -12.643 | 0.04 | air |  |
| 26 | 5.586 | 0.18 | 1.846660 / 23.9 | element 15 |
| 27 | 2.529 | 0.96 | 1.696797 / 55.5 | element 16 |
| 28 | 26.884 | d28 | air |  |
| 29 | infinity | 4.32 | 1.589130 / 61.1 | glass block |
| 30 | infinity | 0.81 | 1.516330 / 64.1 | glass plate |
| 31 | infinity | 0.4088896 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 19 | -1.32942 | 5.70542E-05 | 8.35356E-05 | -1.07854E-05 | 1.02316E-06 | 1.11138E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | lens table of Numerical Values 5 and 6 in text.md |
| f_2 | focal length | position 2 | 6.5 | mm | 0.026 | printed | lens table of Numerical Values 5 and 6 in text.md |
| f_3 | focal length | position 3 | 19.8 | mm | 0.12 | printed | lens table of Numerical Values 5 and 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces 5 and 25 are printed as 1.04 and 0.44. With them the three focal lengths are 1.05, 7.03
  and 22.9 and the picture moves by 0.39 while zooming. With 0.04 for both, the usual small gap
  between the lenses of a group, the focal lengths are 1.000, 6.52 and 19.90 against the printed 1,
  6.5 and 19.8, and the picture stays within 0.02. So 0.04 is used for both. Of all other single
  changes none does this.
- The patent gives all lengths in units of the shortest focal length. They are written here as mm.
- The aspheric constants B, C, D, E and F belong to r^4, r^6, r^8, r^10 and r^12. A and the
  constants of the odd powers are 0.
- The table does not print the distance from the last plate to the image.
- The table was read by an AI from the text of the patent and traced before it was taken.
