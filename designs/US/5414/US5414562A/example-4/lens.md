# Zoom lens, 13 elements, 5.46 to 62.65 mm, f/2.07 to 2.62

- lens: US5414562A/example-4
- source: US5414562A
- example: Example 4 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.46 to 62.65
- f_number: 2.07 to 2.62
- half_field_deg: 29 to 2.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 13 elements and 3 aspheric
surfaces. The focal length is 5.46 to 62.65 mm at f/2.07 to 2.62, with a half field of 29 to 2.75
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
| 1 | 5.46 | 2.07 | 29 | 0.6 | 21.1 | 5.34 | 6.49 | 2.00316 |
| 2 | 17.42 | not given | not given | 11.34 | 10.36 | 2.17 | 9.66 | 2.005034 |
| 3 | 62.65 | 2.62 | 2.75 | 18.5 | 3.2 | 9.86 | 1.97 | 2.052453 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.249 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 19.871 | 6 | 1.6968 / 55.5 | element 2 |
| 3 | 194.076 | 0.15 | air |  |
| 4 | 23.505 | 3 | 1.6968 / 55.5 | element 3 |
| 5 | 58.099 | d5 | air |  |
| 6 | 57.012 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 6.554 | 2.5 | air |  |
| 8 | -13.847 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 13.847 | 1.1 | air |  |
| 10 | 15.54 | 1.55 | 1.84666 / 23.8 | element 6 |
| 11 | -221.311 | d11 | air |  |
| 12 | 16.123 | 1.85 | 1.58913 / 61.2 | element 7 |
| 13 | -194.719 | 1.05 | air |  |
| 14 | -13.986 | 1.4 | 1.492 / 57 | element 8 |
| 15 | -12.791 | d15 | air | asphere |
| 16 | 14.894 | 1.4 | 1.492 / 57 | element 9, asphere |
| 17 | 17.435 | 0.3 | air |  |
| 18 | 27 | 0.7 | 1.84666 / 23.8 | element 10 |
| 19 | 8.864 | 4.05 | 1.6968 / 55.5 | element 11 |
| 20 | -25.843 | d20 | air |  |
| 21 | -19.998 | 1.4 | 1.492 / 57 | element 12 |
| 22 | -14.05 | 1.5 | air | asphere |
| 23 | infinity | 4.9 | 1.51633 / 64.1 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | -1.0467 | 6.8591E-05 | -5.1307E-06 | 2.8909E-07 | -5.7153E-09 |
| 16 | 0.12191 | -5.8456E-05 | 4.5601E-07 | -2.4028E-08 | 2.0014E-10 |
| 22 | -2.8942 | 5.4807E-05 | 5.8114E-07 | -6.8659E-08 | -9.8295E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.46 | mm | 0.0218 | printed | Example 4 in text.md |
| f_2 | focal length | position 2 | 17.42 | mm | 0.0697 | printed | Example 4 in text.md |
| f_3 | focal length | position 3 | 62.65 | mm | 0.251 | printed | Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives three sets of aspheric coefficients without the numbers of their surfaces. They are
  placed here on surfaces 15, 16 and 22: of all orders this is the one for which the rays come
  together best at every zoom position.
- Some digits are read from letters: 0.2890g as 0.28909, 0.4560l as 0.45601, 0.4482g as 0.44829.
- The table was read by an AI from the text of the patent and traced before it was taken.
