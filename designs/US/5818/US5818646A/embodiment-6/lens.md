# Zoom lens, embodiment 6

- lens: US5818646A/embodiment-6
- source: US5818646A
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.85 to 2.87
- half_field_deg: 30.9 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 4 aspheric surfaces. The focal length is 1 to 10 mm at f/1.85 to 2.87, with a half
field of 30.9 to 3.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.9 | 0.17 | 2.46 | 0.85 | 0.17 | 0.6736942 |
| 2 | 4.97 | not given | not given | 2.01 | 0.62 | 0.43 | 0.59 | 0.6852814 |
| 3 | 10 | 2.87 | 3.4 | 2.53 | 0.1 | 0.85 | 0.17 | 0.7053904 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.78 | 0.17 | 1.92307 / 18.9 | element 1 |
| 2 | 4.01 | 1.04 | 1.834 / 37.2 | element 2 |
| 3 | -19.47 | 0.04 | air |  |
| 4 | 3.02 | 0.53 | 1.804 / 46.6 | element 3 |
| 5 | 6.2 | d5 | air |  |
| 6 | 5.36 | 0.12 | 1.88299 / 40.8 | element 4 |
| 7 | 0.96 | 0.49 | air |  |
| 8 | -1.13 | 0.12 | 1.60311 / 60.7 | element 5 |
| 9 | 1.59 | 0.42 | 1.84665 / 23.8 | element 6 |
| 10 | -48.4 | d10 | air |  |
| 11 | 1.45 | 0.53 | 1.58913 / 61.2 | element 7, asphere |
| 12 | 15.74 | 0.17 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 1.63 | 0.13 | 1.92286 / 20.9 | element 8 |
| 15 | 0.94 | 0 | air |  |
| 16 | 0.93 | 0.76 | 1.6691 / 55.4 | element 9, asphere |
| 17 | -3.43 | d17 | air | asphere |
| 18 | -7.88 | 0.12 | 1.6691 / 55.4 | element 10 |
| 19 | 2.55 | 0.18 | air | asphere |
| 20 | infinity | 0.86 | 1.51633 / 64.2 | glass block |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -1.369 | 1.569E-02 | 3.612E-04 | 0 |
| 16 | -0.0789 | -2.803E-02 | 6.339E-03 | 0 |
| 17 | -8.678 | 3.835E-02 | -2.708E-02 | 0 |
| 19 | -54.09 | 3.075E-01 | -5.259E-01 | 4.678E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.01 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 4.97 | mm | 0.05 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.1 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table prints radii and spaces with two decimals only, so the focal lengths agree within 1
  percent and not better.
- The exponents of the aspheric terms stand on a line of their own in the text and are read in the
  order K, B, C, D. The light at all positions then meets within 0.009.
- The table was read by an AI from the text of the patent and traced before it was taken.
