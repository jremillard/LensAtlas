# Zoom lens, 13 elements, 6 to 57.16 mm, f/2.07 to 2.96

- lens: US5414562A/example-5
- source: US5414562A
- example: Example 5 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 57.16
- f_number: 2.07 to 2.96
- half_field_deg: 26.8 to 3.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 13 elements and 3 aspheric
surfaces. The focal length is 6 to 57.16 mm at f/2.07 to 2.96, with a half field of 26.8 to 3.05
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d20 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6 | 2.07 | 26.8 | 0.6 | 19.7 | 4.54 | 7.29 | 2.004989 |
| 2 | 18.27 | not given | not given | 10.62 | 9.68 | 1.87 | 9.97 | 1.998781 |
| 3 | 57.16 | 2.96 | 3.05 | 17.3 | 3 | 8.92 | 2.92 | 2.04742 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.961 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 18.63 | 4.55 | 1.6968 / 55.5 | element 2 |
| 3 | 177.308 | 0.15 | air |  |
| 4 | 23.129 | 2.55 | 1.6968 / 55.5 | element 3 |
| 5 | 58.099 | d5 | air |  |
| 6 | 40.907 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 7.096 | 2.5 | air |  |
| 8 | -12.922 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 12.922 | 1.1 | air |  |
| 10 | 15.628 | 1.55 | 1.84666 / 23.8 | element 6 |
| 11 | -202.676 | d11 | air |  |
| 12 | 16.132 | 1.85 | 1.58913 / 61.2 | element 7 |
| 13 | -194.719 | 1.05 | air |  |
| 14 | -13.986 | 1.4 | 1.492 / 57 | element 8 |
| 15 | -13.759 | d15 | air | asphere |
| 16 | 19.52 | 1.4 | 1.492 / 57 | element 9, asphere |
| 17 | 17.435 | 0.3 | air |  |
| 18 | 19.464 | 0.7 | 1.84666 / 23.8 | element 10 |
| 19 | 8.215 | 4.05 | 1.6968 / 55.5 | element 11 |
| 20 | -25.843 | d20 | air |  |
| 21 | -19.998 | 1.4 | 1.492 / 57 | element 12 |
| 22 | -15.527 | 1.5 | air | asphere |
| 23 | infinity | 4.9 | 1.51633 / 64.1 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -0.80726 | 6.8053E-05 | -4.4829E-06 | 2.9613E-07 | -5.9723E-09 |
| 16 | 0.68287 | -5.9243E-05 | 9.6652E-07 | -2.0376E-08 | 2.2482E-10 |
| 22 | -2.6364 | 5.6735E-05 | 7.7705E-07 | -6.4496E-08 | -8.7562E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | Example 5 in text.md |
| f_2 | focal length | position 2 | 18.27 | mm | 0.0731 | printed | Example 5 in text.md |
| f_3 | focal length | position 3 | 57.16 | mm | 0.229 | printed | Example 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives three sets of aspheric coefficients without the numbers of their surfaces. They are
  placed here on surfaces 15, 16 and 22: of all orders this is the one for which the rays come
  together best at every zoom position.
- Some digits are read from letters: 0.2890g as 0.28909, 0.4560l as 0.45601, 0.4482g as 0.44829.
- The table was read by an AI from the text of the patent and traced before it was taken.
