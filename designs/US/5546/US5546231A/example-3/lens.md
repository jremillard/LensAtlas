# Zoom lens, 10 elements, 4.63 to 44.11 mm, f/1.4

- lens: US5546231A/example-3
- source: US5546231A
- example: Example 3 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.63 to 44.11
- f_number: 1.4
- half_field_deg: 26.8 to 2.9
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Zoom lens employing plastic lenses". It has 10
elements and 5 aspheric surfaces. The focal length is 4.63 to 44.11 mm at f/1.4, with a half field
of 26.8 to 2.9 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 12. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d17 | d19 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.63 | 1.4 | 26.8 | 1 | 18.6 | 5.88 | 7.97 | 1.023351 |
| 2 | 14.4 | not given | not given | 10.48 | 9.12 | 2.99 | 10.86 | 1.003273 |
| 3 | 44.11 | not given | 2.9 | 16.3 | 3.3 | 5.41 | 8.44 | 0.9940585 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 38.842 | 0.8 | 1.84666 / 23.8 | element 1 |
| 2 | 19.541 | 0.2 | air |  |
| 3 | 19.58 | 6.1 | 1.5254 / 56.3 | element 2 |
| 4 | -57.277 | 0.2 | air |  |
| 5 | 16.078 | 3.25 | 1.5254 / 56.3 | element 3 |
| 6 | 46.244 | d6 | air |  |
| 7 | -55.154 | 0.55 | 1.72916 / 54.7 | element 4 |
| 8 | 5.08 | 2.45 | air |  |
| 9 | -10.188 | 1.2 | 1.5254 / 56.3 | element 5, asphere |
| 10 | 7.225 | 2.4 | 1.583 / 30 | element 6 |
| 11 | -33.79 | d11 | air | asphere |
| 12 | 16.373 | 2.8 | 1.492 / 57 | element 7, asphere |
| 13 | -59.378 | d13 | air |  |
| 14 | 15.962 | 4.5 | 1.5254 / 56.3 | element 8, asphere |
| 15 | -9.973 | 1.3 | 1.583 / 30 | element 9 |
| 16 | 10.873 | 4.3 | 1.5254 / 56.3 | element 10 |
| 17 | -11.894 | d17 | air | asphere |
| 18 | infinity | 4.9 | 1.51633 / 64.1 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.1468 | -4.8735E-05 | 2.0382E-05 | -1.0901E-06 | 0 |
| 11 | 0.0031183 | -1.3061E-04 | -1.7009E-06 | -6.3024E-07 | 3.1802E-08 |
| 12 | -2.6485 | 7.5679E-05 | -2.9367E-07 | -8.0807E-08 | 1.3842E-09 |
| 14 | -0.22627 | -1.397E-04 | -5.6784E-07 | 1.1746E-07 | -1.7301E-09 |
| 17 | -0.059759 | 1.0373E-04 | 1.6624E-06 | 2.46E-08 | -7.8601E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 14.4 | mm | 0.0576 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 44.11 | mm | 0.176 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surface 12 as the stop is a choice, not from the patent: with it the picture is sharp up to the
  edge, with the first surface as the stop it is not.
- The F-number of 1.4 is told for the wide end; the patent prints none for the other positions, and
  no image distance.
- Indices marked with a star in the patent belong to plastics.
- The picture stays in place within 0.05 mm over the three positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
