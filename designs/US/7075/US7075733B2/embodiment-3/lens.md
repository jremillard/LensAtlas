# Zoom lens, 7 elements, 8.1 to 15.7 mm, f/2.82 to 3.31

- lens: US7075733B2/embodiment-3
- source: US7075733B2
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 15.7
- f_number: 2.82 to 3.31
- half_field_deg: 29.3 to 16.15
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and image pickup apparatus
including the same". It has 7 elements and 2 aspheric surfaces. The focal length is 8.1 to 15.7 mm
at f/2.82 to 3.31, with a half field of 29.3 to 16.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 2.82 | 29.3 | 11.24 | 6.06 | 4.23 | 3.13686 |
| 2 | 11 | not given | not given | 6.86 | 11.36 | 3.29 | 3.144486 |
| 3 | 15.7 | 3.31 | 16.15 | 3 | 18.68 | 2.2 | 3.138993 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.426 | 2.5 | 1.712995 / 53.9 | element 1 |
| 2 | 5.374 | 2.97 | air |  |
| 3 | 25.82 | 1.7 | 1.84666 / 23.8 | element 2, asphere |
| 4 | 337.253 | d4 | air |  |
| 5 | infinity | 1.03 | air | stop |
| 6 | 6.361 | 2.79 | 1.73077 / 40.5 | element 3, asphere |
| 7 | 58.02 | 0.73 | 1.698947 / 30.1 | element 4 |
| 8 | 5.84 | 0.87 | air |  |
| 9 | 20.744 | 0.73 | 1.84666 / 23.8 | element 5 |
| 10 | 8.821 | 2.65 | 1.696797 / 55.5 | element 6 |
| 11 | -16.616 | d11 | air |  |
| 12 | 20.287 | 2.21 | 1.644757 / 57.8 | element 7 |
| 13 | -2587.247 | d13 | air |  |
| 14 | infinity | 2 | 1.51633 / 64.1 | plate |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 3.52168E-04 | 2.27503E-06 | 1.69721E-07 | 4.03257E-09 |
| 6 | -1.65377 | 5.70807E-04 | 1.04001E-07 | 4.58874E-08 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.0324 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.044 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 15.7 | mm | 0.0628 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the space between the stop and surface 6 is printed as 1.30 and taken as 1.03,
  as in embodiment 2, which has the same second lens group (surfaces 5 to 11). Then all three
  printed focal lengths follow and the image stays in place; as printed the focal lengths are 1.1 to
  1.4 % short and the image moves by 0.2 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
