# Zoom lens, embodiment 2

- lens: US5818646A/embodiment-2
- source: US5818646A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.85 to 2.96
- half_field_deg: 30.85 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 3 aspheric surfaces. The focal length is 1 to 10 mm at f/1.85 to 2.96, with a half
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
| 1 | 1 | 1.85 | 30.85 | 0.17 | 2.46 | 0.75 | 0.17 | 0.7850938 |
| 2 | 3.11 | not given | not given | 1.59 | 1.04 | 0.36 | 0.56 | 0.7826354 |
| 3 | 10 | 2.96 | 3.4 | 2.53 | 0.1 | 0.75 | 0.17 | 0.7965478 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.494 | 0.17 | 1.846659 / 23.8 | element 1 |
| 2 | 3.664 | 1.05 | 1.696797 / 55.5 | element 2 |
| 3 | -19.061 | 0.04 | air |  |
| 4 | 3.067 | 0.53 | 1.804 / 46.6 | element 3 |
| 5 | 7.666 | d5 | air |  |
| 6 | 6.899 | 0.12 | 1.882997 / 40.8 | element 4 |
| 7 | 0.916 | 0.48 | air |  |
| 8 | -1.179 | 0.12 | 1.603112 / 60.7 | element 5 |
| 9 | 1.469 | 0.42 | 1.846659 / 23.8 | element 6 |
| 10 | -18.57 | d10 | air |  |
| 11 | 1.443 | 0.54 | 1.583126 / 59.4 | element 7, asphere |
| 12 | 14.48 | 0.17 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | 1.605 | 0.12 | 1.922862 / 20.9 | element 8 |
| 15 | 0.906 | 0.77 | 1.6691 / 55.4 | element 9 |
| 16 | -3.936 | d16 | air | asphere |
| 17 | -9.235 | 0.12 | 1.6691 / 55.4 | element 10 |
| 18 | 2.7 | 0.18 | air | asphere |
| 19 | infinity | 0.85 | 1.51633 / 64.2 | glass block |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 11 | -2.31116 | 4.83193E-02 | -4.74943E-03 | 0 |
| 16 | -30.7809 | 4.7765E-02 | -7.49379E-03 | 0 |
| 18 | -64.16 | 2.5934E-01 | -2.45854E-01 | 2.99765E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 3.11 | mm | 0.0124 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table prints D10 = 0.15 for the far position. D5 + D10 is 2.63 at the other two positions and
  in the other examples; with 0.10 the sum stays 2.63 and the far focal length is 10.01 instead of
  9.81, so 0.10 is used.
- The table was read by an AI from the text of the patent and traced before it was taken.
