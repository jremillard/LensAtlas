# Video camera zoom lens, 13 elements, 4.16 to 56.49 mm, f/1.24 to 2.05

- lens: US6038081A/example-1
- source: US6038081A
- example: Example 1 in text.md
- type: video camera zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.16 to 56.49
- f_number: 1.24 to 2.05
- half_field_deg: 30.6 to 2.3
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of four groups for a video camera, 14 times, with 7 plastic lenses and 7 aspheric
surfaces. The first lens, the biggest one, is plastic too, which makes the zoom light. By Konica.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 11. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d14 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.16 | 1.24 | 30.6 | 0.5 | 25.6 | 5.08 | 6.33 | 2.007997 |
| 2 | 15.33 | not given | not given | 14.94 | 11.16 | 2.06 | 9.35 | 2.011165 |
| 3 | 56.49 | 2.05 | 2.3 | 22.78 | 3.32 | 5.02 | 6.39 | 2.035912 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 56.516 | 10.6 | 1.541 / 53 | element 1, asphere |
| 2 | -28.352 | 2 | 1.583 / 30 | element 2 |
| 3 | 89.82 | 0.2 | air | asphere |
| 4 | 27.897 | 4.9 | 1.6968 / 55.5 | element 3 |
| 5 | -326.707 | d5 | air |  |
| 6 | 67.765 | 0.55 | 1.816 / 46.6 | element 4 |
| 7 | 5.583 | 3.5 | air |  |
| 8 | -9.349 | 1.65 | 1.497 / 56 | element 5, asphere |
| 9 | 7.664 | 3.1 | 1.583 / 30 | element 6 |
| 10 | -31.321 | d10 | air | asphere |
| 11 | 17.459 | 3.5 | 1.51823 / 59 | element 7 |
| 12 | -96.837 | 0.8 | air |  |
| 13 | -30 | 1.5 | 1.583 / 30 | element 8 |
| 14 | -32.443 | d14 | air | asphere |
| 15 | 16.522 | 4.6 | 1.497 / 56 | element 9, asphere |
| 16 | -19.99 | 1.8 | 1.583 / 30 | element 10 |
| 17 | 30.139 | 0.5 | air | asphere |
| 18 | 18.857 | 0.6 | 1.84666 / 23.8 | element 11 |
| 19 | 10.55 | 3.85 | 1.6968 / 55.5 | element 12 |
| 20 | -29.102 | d20 | air |  |
| 21 | infinity | 4.48 | 1.51633 / 64.1 | element 13 |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 2.4687 | -6.1883E-06 | 3.4779E-08 | -1.7132E-10 | 4.2697E-13 | -3.888E-16 |
| 3 | 7.859 | -3.105E-06 | 7.122E-08 | -4.364E-10 | 1.4502E-12 | -1.7492E-15 |
| 8 | -1.1613 | 2.3967E-04 | -1.3799E-05 | -1.947E-08 | 7.395E-08 | -3.4722E-09 |
| 10 | -0.083891 | 8.1537E-05 | -5.9824E-06 | 2.4032E-07 | -6.9669E-09 | 0 |
| 14 | -0.08902 | 8.154E-06 | 1.5104E-06 | -2.4161E-08 | 1.2701E-10 | 0 |
| 15 | -1.312 | 3.877E-06 | 2.5109E-06 | -1.0716E-08 | -5.8623E-10 | 7.305E-12 |
| 17 | 1.5596 | 1.2411E-04 | -3.7295E-06 | 3.472E-07 | -1.0124E-08 | 1.0318E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.16 | mm | 0.02 | printed | Example 1 in text.md |
| f_2 | focal length | position 2 | 15.33 | mm | 0.02 | printed | Example 1 in text.md |
| f_3 | focal length | position 3 | 56.49 | mm | 0.02 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Lost minus sign: the radius of surface 13 is printed as 30.000 and taken as -30.000. Only so do
  all three focal lengths follow.
- The place of the stop is not printed. Surface 11, the front of the third group, is a usual place.
- 7 of the lenses are made of plastic (marked * in the table).
- The table was read by an AI from the text of the patent and traced before it was taken.
