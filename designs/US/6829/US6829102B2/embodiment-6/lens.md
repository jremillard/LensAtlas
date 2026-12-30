# Zoom lens, 8 elements, 5.97 to 16.88 mm, f/2.61 to 4.42

- lens: US6829102B2/embodiment-6
- source: US6829102B2
- example: Embodiment 6 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.97 to 16.88
- f_number: 2.61 to 4.42
- half_field_deg: 39.23 to 15.54
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens, and camera and portable information
terminal for utilizing zoom lens". It has 8 elements and 4 aspheric surfaces. The focal length is
5.97 to 16.88 mm at f/2.61 to 4.42, with a half field of 39.23 to 15.54 degrees. The table gives 3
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

| position | focal length | F-number | half field (deg) | d6 | d14 | d16 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.97 | 2.61 | 39.23 | 19.937 | 2.091 | 5.563 | 1.017544 |
| 2 | 10.05 | not given | not given | 8.1256 | 8.138 | 5.198 | 1.026388 |
| 3 | 16.88 | 4.42 | 15.54 | 1.653 | 19.386 | 3.061 | 1.046135 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 74.836 | 1.2 | 1.7587 / 50.25 | element 1 |
| 2 | 10.02 | 1.22 | air |  |
| 3 | 16.383 | 1.2 | 1.7433 / 49.3 | element 2 |
| 4 | 6.929 | 3.34 | air | asphere |
| 5 | 16.161 | 2.49 | 1.713 / 28.7 | element 3 |
| 6 | -3217.674 | d6 | air |  |
| 7 | infinity | 1 | air | stop |
| 8 | 8.898 | 1.88 | 1.7082 / 49.7 | element 4, asphere |
| 9 | 65.034 | 2.75 | air |  |
| 10 | 12.017 | 1 | 1.8461 / 24.5 | element 5 |
| 11 | 5.087 | 1.76 | 1.4923 / 69.8 | element 6 |
| 12 | 9.649 | 0.56 | air |  |
| 13 | 58.829 | 1.95 | 1.5891 / 61.3 | element 7 |
| 14 | -21.754 | d14 | air | asphere |
| 15 | 16.096 | 1.77 | 1.5891 / 61.3 | element 8, asphere |
| 16 | 48.721 | d16 | air |  |
| 17 | infinity | 3.33 | 1.5168 / 64.2 | filter or cover plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 |
|---|---|---|---|---|---|---|---|---|---|
| 4 | 0 | -4.11852E-04 | -7.53431E-06 | 3.58811E-07 | -2.36179E-08 | 4.9707E-10 | -3.39446E-13 | -1.55371E-13 | 1.33056E-15 |
| 8 | 0 | -1.10542E-04 | -1.34623E-06 | 6.33679E-08 | -2.84499E-09 | 0 | 0 | 0 | 0 |
| 14 | 0 | 5.47595E-05 | 1.53645E-06 | -4.2502E-08 | -4.03161E-10 | 0 | 0 | 0 | 0 |
| 15 | 0 | -3.18733E-05 | 3.50103E-06 | -1.56928E-07 | 3.11523E-09 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.97 | mm | 0.0239 | printed | Embodiment 6 in text.md |
| f_2 | focal length | position 2 | 10.05 | mm | 0.0402 | printed | Embodiment 6 in text.md |
| f_3 | focal length | position 3 | 16.88 | mm | 0.0675 | printed | Embodiment 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint: the text prints A4 of surface 4 as +0.411852E-3 and A6 as -0.753431E-6. With
  -0.411852E-3 and -0.753431E-5, the sign and size of embodiments 9 to 15, the light meets in one
  point.
- The table was read by an AI from the text of the patent and traced before it was taken.
