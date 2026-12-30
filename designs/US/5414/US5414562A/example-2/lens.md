# Zoom lens, 12 elements, 5.86 to 61.84 mm, f/2.07 to 2.92

- lens: US5414562A/example-2
- source: US5414562A
- example: Example 2 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.86 to 61.84
- f_number: 2.07 to 2.92
- half_field_deg: 27.35 to 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens". It has 12 elements and 3 aspheric
surfaces. The focal length is 5.86 to 61.84 mm at f/2.07 to 2.92, with a half field of 27.35 to 2.8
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
| 1 | 5.86 | 2.07 | 27.35 | 0.5 | 17.6 | 4.46 | 7.48 | 2.014742 |
| 2 | 18.31 | not given | not given | 9.5 | 8.6 | 1.78 | 10.16 | 1.973439 |
| 3 | 61.84 | 2.92 | 2.8 | 15.5 | 2.6 | 9.94 | 2 | 2.087609 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.617 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 16.42 | 5.1 | 1.6968 / 55.5 | element 2 |
| 3 | 167.152 | 0.15 | air |  |
| 4 | 20.563 | 2.4 | 1.6968 / 55.5 | element 3 |
| 5 | 43.804 | d5 | air |  |
| 6 | 35.198 | 0.6 | 1.7725 / 49.6 | element 4 |
| 7 | 6.122 | 2.7 | air |  |
| 8 | -11.795 | 0.6 | 1.7725 / 49.6 | element 5 |
| 9 | 11.795 | 1 | air |  |
| 10 | 14.48 | 1.6 | 1.84666 / 23.8 | element 6 |
| 11 | -139.973 | d11 | air |  |
| 12 | 17.915 | 1.9 | 1.58913 / 61.2 | element 7 |
| 13 | -43.841 | 0.9 | air |  |
| 14 | -14.261 | 1.4 | 1.583 / 30 | element 8 |
| 15 | -15.673 | d15 | air | asphere |
| 16 | 17.953 | 0.7 | 1.84666 / 23.8 | element 9 |
| 17 | 8.078 | 4.6 | 1.62299 / 58.2 | element 10 |
| 18 | -19.084 | d18 | air | asphere |
| 19 | -20 | 1.4 | 1.492 / 57 | element 11 |
| 20 | -17.714 | 1.32 | air | asphere |
| 21 | infinity | 4.9 | 1.51633 / 64.1 | element 12 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 15 | 2.2772 | 1.8863E-04 | -6.0059E-06 | 3.9695E-07 | -7.4531E-09 |
| 18 | -0.67699 | 2.4497E-05 | -1.8724E-07 | -3.9747E-09 | -2.4862E-10 |
| 20 | -3.8993 | -1.3676E-06 | -2.3742E-06 | 9.7103E-08 | -1.7929E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.86 | mm | 0.0234 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 18.31 | mm | 0.0732 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 61.84 | mm | 0.247 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives three sets of aspheric coefficients without the numbers of their surfaces. They are
  placed here on surfaces 15, 18 and 20: of all orders this is the one for which the rays come
  together best at every zoom position.
- The table was read by an AI from the text of the patent and traced before it was taken.
