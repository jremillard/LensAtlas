# Zoom lens, 12 elements, 36.2 to 194.03 mm, f/4.1 to 9.1

- lens: US5078481A/embodiment-6
- source: US5078481A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 194.03
- f_number: 4.1 to 9.1
- half_field_deg: 31 to 6.35
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Magnification changing lens". It has 12
elements and 1 aspheric surface. The focal length is 36.2 to 194.03 mm at f/4.1 to 9.1, with a half
field of 31 to 6.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 36.2 | 4.1 | 31 | 52.43 | 13.1 | 0.44 | 9.28629 |
| 2 | 94.85 | not given | not given | 11.75 | 12.13 | 18.49 | 21.86102 |
| 3 | 194.03 | 9.1 | 6.35 | 0.73 | 10.53 | 22.26 | 64.27653 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -149.18 | 1.44 | 1.6968 / 55.5 | element 1 |
| 2 | 46.98 | 0.19 | air |  |
| 3 | 32.88 | 3.76 | 1.69895 / 30.1 | element 2 |
| 4 | 43.35 | d4 | air |  |
| 5 | 41.67 | 2.85 | 1.56013 / 47 | element 3 |
| 6 | -329.64 | 0.18 | air |  |
| 7 | 24.65 | 4.78 | 1.56013 / 47 | element 4 |
| 8 | 254.11 | 1.96 | air |  |
| 9 | -76.23 | 7.56 | 1.84666 / 23.9 | element 5 |
| 10 | 57.9 | 2.32 | air |  |
| 11 | 123.93 | 4.08 | 1.70154 / 41.2 | element 6 |
| 12 | -79.81 | 1.2 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 63.98 | 3.02 | 1.60729 / 49.2 | element 7 |
| 15 | -22.78 | 0.76 | air |  |
| 16 | -23.64 | 1.21 | 1.757 / 47.8 | element 8 |
| 17 | -41.91 | 1.7 | air |  |
| 18 | -15.49 | 1.52 | 1.7725 / 49.6 | element 9, asphere |
| 19 | -54.08 | d19 | air |  |
| 20 | -1187.44 | 5.13 | 1.66998 / 39.3 | element 10 |
| 21 | -21.99 | 0.14 | air |  |
| 22 | -81.14 | 1.3 | 1.834 / 37.2 | element 11 |
| 23 | 281.16 | 5.65 | air |  |
| 24 | -15.26 | 1.52 | 1.62299 / 58.1 | element 12 |
| 25 | -40.14 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 18 | 0 | 1.68E-05 | 1.53E-07 | -4.36E-09 | 4.43E-11 | -6.44E-14 | 2.03E-15 | -4.06E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 94.85 | mm | 0.379 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 194.03 | mm | 0.776 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms of surface 18 are printed as B to h; they belong to the powers 4 to 16 (A,
  zero, to the power 2).
- The term D is printed as "-4, 36 x 10^-9".
- The table was read by an AI from the text of the patent and traced before it was taken.
