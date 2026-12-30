# Zoom lens, 12 elements, 5.45 to 56.98 mm, f/1.86 to 2.31

- lens: US5414562A/example-3
- source: US5414562A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.45 to 56.98
- f_number: 1.86 to 2.31
- half_field_deg: 29.05 to 3.05
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 12 elements and 3 aspheric
surfaces. The focal length is 5.45 to 56.98 mm at f/1.86 to 2.31, with a half field of 29.05 to 3.05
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

| position | focal length | F-number | half field (deg) | d5 | d11 | d15 | d18 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.45 | 1.86 | 29.05 | 0.5 | 19.9 | 4.99 | 5.73 | 2.019726 |
| 2 | 16.91 | not given | not given | 10.88 | 9.52 | 2.64 | 8.08 | 1.992673 |
| 3 | 56.98 | 2.31 | 3.05 | 17.8 | 2.6 | 8.18 | 2.55 | 2.078214 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.726 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 19.449 | 6.3 | 1.6968 / 55.5 | element 2 |
| 3 | 150.623 | 0.15 | air |  |
| 4 | 22.062 | 3 | 1.6968 / 55.5 | element 3 |
| 5 | 48.434 | d5 | air |  |
| 6 | 26.888 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 6.23 | 3.35 | air |  |
| 8 | -12.607 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 12.607 | 1 | air |  |
| 10 | 15.126 | 1.8 | 1.84666 / 23.8 | element 6 |
| 11 | -104.232 | d11 | air |  |
| 12 | 19.418 | 1.9 | 1.58913 / 61.2 | element 7 |
| 13 | -38.954 | 0.9 | air |  |
| 14 | -14.261 | 1.4 | 1.583 / 30 | element 8 |
| 15 | -17.088 | d15 | air | asphere |
| 16 | 15.692 | 0.7 | 1.84666 / 23.8 | element 9 |
| 17 | 7.705 | 4.8 | 1.62299 / 58.2 | element 10 |
| 18 | -19.599 | d18 | air | asphere |
| 19 | -20 | 1.4 | 1.492 / 57 | element 11 |
| 20 | -18.082 | 1.88 | air | asphere |
| 21 | infinity | 4.9 | 1.51633 / 64.1 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 3.3736 | 1.7476E-04 | -5.9792E-06 | 3.9703E-07 | -7.4528E-09 |
| 18 | -1.6753 | 2.9425E-05 | -2.8964E-07 | -4.5149E-09 | -2.5024E-10 |
| 20 | -1.9349 | -7.1472E-06 | -2.3537E-06 | 9.7145E-08 | -1.7924E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.45 | mm | 0.0218 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 16.91 | mm | 0.0676 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 56.98 | mm | 0.228 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives three sets of aspheric coefficients without the numbers of their surfaces. They are
  placed here on surfaces 15, 18 and 20: of all orders this is the one for which the rays come
  together best at every zoom position.
- The table was read by an AI from the text of the patent and traced before it was taken.
