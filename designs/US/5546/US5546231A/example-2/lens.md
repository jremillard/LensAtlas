# Zoom lens, 10 elements, 4.63 to 44.11 mm, f/1.4

- lens: US5546231A/example-2
- source: US5546231A
- example: Example 2 in text.md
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
| 1 | 4.63 | 1.4 | 26.8 | 1 | 19.2 | 5.97 | 7.08 | 1.00801 |
| 2 | 14.82 | not given | not given | 11.06 | 9.14 | 2.88 | 10.17 | 1.019239 |
| 3 | 44.11 | not given | 2.9 | 16.9 | 3.3 | 4.92 | 8.13 | 1.016745 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.975 | 1.2 | 1.583 / 30 | element 1 |
| 2 | 16.758 | 0.2 | air |  |
| 3 | 16.927 | 6.8 | 1.48749 / 70.2 | element 2 |
| 4 | -62.088 | 0.2 | air |  |
| 5 | 17.233 | 3.1 | 1.5254 / 56.3 | element 3 |
| 6 | 48.592 | d6 | air |  |
| 7 | -62.078 | 0.55 | 1.72916 / 54.7 | element 4 |
| 8 | 5.1 | 2.35 | air |  |
| 9 | -10.304 | 1.2 | 1.5254 / 56.3 | element 5, asphere |
| 10 | 7.348 | 2.4 | 1.583 / 30 | element 6 |
| 11 | -33.796 | d11 | air | asphere |
| 12 | 14.856 | 2.9 | 1.492 / 57 | element 7, asphere |
| 13 | -50 | d13 | air |  |
| 14 | 16.187 | 4.5 | 1.5254 / 56.3 | element 8, asphere |
| 15 | -10.192 | 1.3 | 1.5834 / 30 | element 9 |
| 16 | 11.14 | 4.3 | 1.5254 / 56.3 | element 10 |
| 17 | -12.758 | d17 | air | asphere |
| 18 | infinity | 4.9 | 1.51633 / 64.1 | plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -1.0389 | 5.6732E-05 | 5.6748E-06 | -7.2019E-07 | 0 |
| 11 | 0.0044193 | -9.4066E-05 | -9.8544E-06 | 1.2782E-08 | 6.6205E-09 |
| 12 | -2.6747 | 5.0118E-05 | 1.5318E-06 | -1.0196E-07 | 1.3842E-09 |
| 14 | -0.090173 | -8.3787E-05 | -2.1086E-06 | 1.2849E-07 | -1.7031E-09 |
| 17 | -0.19878 | 1.5208E-04 | 1.3108E-07 | 2.7325E-08 | -5.653E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.63 | mm | 0.0185 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 14.82 | mm | 0.0593 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 44.11 | mm | 0.176 | printed | Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A4 of surface 17 is printed as "1.52.08" x 10^-4 and read as 1.5208 x 10^-4.
- Surface 12 as the stop is a choice, not from the patent: with it the picture is sharp up to the
  edge, with the first surface as the stop it is not.
- The F-number of 1.4 is told for the wide end; the patent prints none for the other positions, and
  no image distance.
- Indices marked with a star in the patent belong to plastics.
- The picture stays in place within 0.05 mm over the three positions.
- The table of the variable spaces gives 4.63 mm for the shortest focal length, the heading of this
  example 4.33; 4.63 follows from the table.
- The table was read by an AI from the text of the patent and traced before it was taken.
