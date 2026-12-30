# Zoom lens, embodiment 7

- lens: US5818646A/embodiment-7
- source: US5818646A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.85 to 3.12
- half_field_deg: 30.85 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 5 aspheric surfaces. The focal length is 1 to 10 mm at f/1.85 to 3.12, with a half
field of 30.85 to 3.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 30.85 | 0.17 | 2.39 | 0.93 | 0.17 | 0.8737767 |
| 2 | 5.01 | not given | not given | 1.96 | 0.6 | 0.45 | 0.64 | 0.9020118 |
| 3 | 10 | 3.12 | 3.4 | 2.46 | 0.1 | 0.93 | 0.17 | 0.9072988 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.63 | 0.17 | 1.92286 / 21.3 | element 1 |
| 2 | 3.73 | 0.96 | 1.804 / 46.6 | element 2 |
| 3 | -14 | 0.04 | air |  |
| 4 | 2.91 | 0.47 | 1.834 / 37.2 | element 3 |
| 5 | 6.27 | d5 | air |  |
| 6 | 5.66 | 0.12 | 1.88299 / 40.8 | element 4 |
| 7 | 0.97 | 0.46 | air |  |
| 8 | -1.14 | 0.12 | 1.71999 / 50.3 | element 5 |
| 9 | 1.33 | 0.46 | 1.84665 / 23.8 | element 6 |
| 10 | -7.71 | d10 | air |  |
| 11 | 1.66 | 0.49 | 1.58312 / 59.4 | element 7, asphere |
| 12 | -19.39 | 0.17 | air | asphere |
| 13 | infinity | d13 | air | stop |
| 14 | 1.64 | 0.12 | 1.92286 / 21.3 | element 8 |
| 15 | 0.92 | 0.65 | 1.6779 / 55.3 | element 9 |
| 16 | -4.74 | d16 | air | asphere |
| 17 | -5.9 | 0.12 | 1.6935 / 53.2 | element 10, asphere |
| 18 | 3.95 | 0.18 | air | asphere |
| 19 | infinity | 0.85 | 1.51633 / 64.2 | glass block |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 11 | -1.21 | 8.608E-03 | -3.275E-02 | 8.391E-03 | -7.306E-03 |
| 12 | -426.4 | 4.438E-03 | -3.434E-02 | 0 | 0 |
| 16 | -86.64 | -2.633E-02 | 1.315E-01 | -1.822E-01 | 7.972E-02 |
| 17 | -152.9 | 9.781E-02 | -1.234E-01 | 0 | 0 |
| 18 | -27.19 | 2.309E-01 | -1.58E-01 | 4.776E-02 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.01 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 5.01 | mm | 0.05 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.1 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table prints radii and spaces with two decimals only, so the focal lengths agree within 1
  percent and not better.
- The table was read by an AI from the text of the patent and traced before it was taken.
