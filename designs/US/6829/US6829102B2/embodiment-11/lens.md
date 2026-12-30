# Zoom lens, 9 elements, 5.93 to 16.86 mm, f/2.8 to 4.67

- lens: US6829102B2/embodiment-11
- source: US6829102B2
- example: Embodiment 11 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.93 to 16.86
- f_number: 2.8 to 4.67
- half_field_deg: 39.18 to 15.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, and camera and portable information
terminal for utilizing zoom lens". It has 9 elements and 3 aspheric surfaces. The focal length is
5.93 to 16.86 mm at f/2.8 to 4.67, with a half field of 39.18 to 15.54 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d15 | d17 | d19 |
|---|---|---|---|---|---|---|---|
| 1 | 5.93 | 2.8 | 39.18 | 20.29 | 4.07 | 4.205 | 1.000353 |
| 2 | 10.04 | not given | not given | 8.28 | 9.24 | 4.046 | 0.999713 |
| 3 | 16.86 | 4.67 | 15.54 | 1.52 | 18.25 | 3.131 | 1.000117 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.153 | 1.5 | 1.7725 / 49.62 | element 1 |
| 2 | 8.488 | 2.33 | air |  |
| 3 | 29.611 | 1.2 | 1.7433 / 49.33 | element 2 |
| 4 | 8.616 | 2.74 | air | asphere |
| 5 | 15.215 | 2.37 | 1.71736 / 29.5 | element 3 |
| 6 | 274.175 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 9.107 | 1.77 | 1.8042 / 46.5 | element 4, asphere |
| 9 | 57.756 | 1.4 | air |  |
| 10 | 10.88 | 0.88 | 1.82027 / 29.7 | element 5 |
| 11 | 5.494 | 2.41 | 1.48749 / 70.44 | element 6 |
| 12 | 16.048 | 0.8 | 1.84666 / 23.78 | element 7 |
| 13 | 7.345 | 0.59 | air |  |
| 14 | 29.391 | 1.6 | 1.7725 / 49.62 | element 8 |
| 15 | -27.788 | d15 | air |  |
| 16 | 17.406 | 1.88 | 1.58913 / 61.25 | element 9, asphere |
| 17 | 111.481 | d17 | air |  |
| 18 | infinity | 1.98 | 1.5168 / 64.2 | filter or cover plate |
| 19 | infinity | d19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -2.32229E-04 | -6.31837E-06 | 4.27101E-07 | -2.21703E-08 | 4.75981E-10 | -6.35199E-13 | -1.3656E-13 | 1.51878E-15 |
| 8 | 0 | -1.16901E-04 | -3.08214E-08 | -6.84811E-08 | 1.84472E-09 | 0 | 0 | 0 | 0 |
| 16 | 0 | -4.24072E-05 | 5.78346E-06 | -2.30527E-07 | 3.88547E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.93 | mm | 0.0237 | printed | Embodiment 11 in text.md |
| f_2 | focal length | position 2 | 10.04 | mm | 0.0402 | printed | Embodiment 11 in text.md |
| f_3 | focal length | position 3 | 16.86 | mm | 0.0674 | printed | Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the text gives A10 of surface 4 and A14 of surface 4 with a positive power of ten; the
  minus sign of the exponent is lost.
- The text lists A16 of surface 4 twice; the second one is A18, as in the other embodiments.
- The table was read by an AI from the text of the patent and traced before it was taken.
