# Zoom lens, 13 elements, 6 to 63 mm, f/2.07 to 2.96

- lens: US5414562A/example-1
- source: US5414562A
- example: Example 1 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6 to 63
- f_number: 2.07 to 2.96
- half_field_deg: 26.8 to 2.75
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 13 elements and 3 aspheric
surfaces. The focal length is 6 to 63 mm at f/2.07 to 2.96, with a half field of 26.8 to 2.75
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
| 1 | 6 | 2.07 | 26.8 | 0.6 | 19.25 | 5.04 | 7.71 | 1.998418 |
| 2 | 18.75 | not given | not given | 10.5 | 9.35 | 2.36 | 10.38 | 1.992291 |
| 3 | 63 | 2.96 | 2.75 | 17.1 | 2.75 | 10.93 | 1.82 | 2.044502 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.938 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 18.376 | 4.65 | 1.6968 / 55.5 | element 2 |
| 3 | 185.307 | 0.15 | air |  |
| 4 | 22.413 | 2.5 | 1.6968 / 55.5 | element 3 |
| 5 | 56.876 | d5 | air |  |
| 6 | 33.464 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 6.886 | 2.7 | air |  |
| 8 | -12.231 | 0.55 | 1.7725 / 49.6 | element 5 |
| 9 | 12.231 | 1 | air |  |
| 10 | 14.914 | 1.55 | 1.84666 / 23.8 | element 6 |
| 11 | -188.555 | d11 | air |  |
| 12 | 19.768 | 1.95 | 1.58913 / 61.2 | element 7 |
| 13 | -40.712 | 0.7 | air |  |
| 14 | -14.261 | 1.4 | 1.583 / 30 | element 8 |
| 15 | -15.951 | d15 | air | asphere |
| 16 | 19.757 | 1.4 | 1.492 / 57 | element 9, asphere |
| 17 | 19.099 | 0.2 | air |  |
| 18 | 21.304 | 0.7 | 1.84666 / 23.8 | element 10 |
| 19 | 8.584 | 4.05 | 1.6968 / 55.5 | element 11 |
| 20 | -23.894 | d20 | air |  |
| 21 | -20 | 1.4 | 1.492 / 57 | element 12 |
| 22 | -16.088 | 1.2 | air | asphere |
| 23 | infinity | 4.9 | 1.51633 / 64.1 | element 13 |
| 24 | infinity | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 1.8941 | 1.2368E-04 | -4.5856E-06 | 3.2546E-07 | -6.1608E-09 |
| 16 | -0.17842 | -5.1118E-05 | 1.5623E-07 | 1.7595E-08 | -2.0593E-10 |
| 22 | -3.9583 | 5.2448E-05 | -2.0229E-06 | 1.4852E-08 | -6.111E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6 | mm | 0.024 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 18.75 | mm | 0.075 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 63 | mm | 0.252 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives three sets of aspheric coefficients without the numbers of their surfaces. They are
  placed here on surfaces 15, 16 and 22: of all orders this is the one for which the rays come
  together best at every zoom position.
- The radius of surface 20 is printed as "- 23.894".
- The table was read by an AI from the text of the patent and traced before it was taken.
