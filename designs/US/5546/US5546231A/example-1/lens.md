# Zoom lens, 10 elements, 4.33 to 49.39 mm, f/1.4

- lens: US5546231A/example-1
- source: US5546231A
- example: Example 1 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.33 to 49.39
- f_number: 1.4
- half_field_deg: 29 to 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens employing plastic lenses". It has 10
elements and 5 aspheric surfaces. The focal length is 4.33 to 49.39 mm at f/1.4, with a half field
of 29 to 2.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d16 | d18 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.33 | 1.4 | 29 | 1.1 | 19.6 | 5.85 | 6.7 | 0.9016367 |
| 2 | 14.65 | not given | not given | 11.61 | 9.09 | 2.66 | 9.89 | 0.9126093 |
| 3 | 49.39 | not given | 2.8 | 17.7 | 3 | 5.05 | 7.5 | 0.8617756 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.013 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 20.25 | 6.1 | 1.6968 / 55.5 | element 2 |
| 3 | -233.449 | 0.2 | air |  |
| 4 | 17.672 | 3.2 | 1.4996 / 56.1 | element 3 |
| 5 | 38.993 | d5 | air |  |
| 6 | -57.362 | 0.55 | 1.72916 / 54.7 | element 4 |
| 7 | 4.958 | 2.65 | air |  |
| 8 | -9.687 | 1.1 | 1.51 / 55.8 | element 5, asphere |
| 9 | 7.272 | 2.4 | 1.583 / 30 | element 6 |
| 10 | -39.88 | d10 | air | asphere |
| 11 | 16.493 | 2.9 | 1.4996 / 56.1 | element 7, asphere |
| 12 | -40.095 | d12 | air |  |
| 13 | 14.509 | 4.7 | 1.4996 / 56.1 | element 8, asphere |
| 14 | -9.866 | 1.3 | 1.583 / 30 | element 9 |
| 15 | 10.776 | 4.7 | 1.4996 / 56.1 | element 10 |
| 16 | -10.46 | d16 | air | asphere |
| 17 | infinity | 4.9 | 1.51633 / 64.1 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -1.2483 | 4.0978E-04 | -1.0641E-05 | 2.5994E-07 | 0 |
| 10 | 0.002208 | -1.7389E-05 | 1.0534E-05 | -2.5511E-06 | 1.0458E-07 |
| 11 | -2.917 | 5.1991E-05 | 1.5165E-06 | -9.6374E-08 | 1.3842E-09 |
| 13 | -0.20522 | -1.421E-04 | -1.1186E-06 | 2.9435E-08 | -2.5033E-10 |
| 16 | -0.21247 | 1.5486E-04 | -1.1866E-06 | 4.4687E-08 | -7.8601E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.33 | mm | 0.026 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 14.65 | mm | 0.094 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 49.39 | mm | 0.34 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 11 as the stop is a choice, not from the patent: with it the picture is sharp up to the
  edge, with the first surface as the stop it is not.
- The F-number of 1.4 is told for the wide end; the patent prints none for the other positions, and
  no image distance.
- Indices marked with a star in the patent belong to plastics.
- The picture stays in place within 0.05 mm over the three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
