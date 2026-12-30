# Zoom lens, 16 elements, 28.8 to 194 mm, f/2.9

- lens: US6055114A/example-10
- source: US6055114A
- example: Example 10 in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.8 to 194
- f_number: 2.9
- half_field_deg: 37.74 to 6.125
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens optical system". It has 16 elements and
2 aspheric surfaces. The focal length is 28.8 to 194 mm at f/2.9, with a half field of 37.74 to
6.125 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d20 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 28.8 | 2.9 | 37.74 | 1.5 | 6.1351 | 47.5617 | 28.5968 | 3.5114 | 38.00582 |
| 2 | 70 | 2.9 | 16.525 | 24.9218 | 8.282 | 21.0223 | 10.7612 | 4.7114 | 59.50413 |
| 3 | 140 | 2.9 | 8.455 | 44.0987 | 9.282 | 9.0376 | 3.8044 | 5.0392 | 66.51674 |
| 4 | 194 | 2.9 | 6.125 | 50.5007 | 12.4744 | 1.75 | 1.1 | 4.6703 | 69.64586 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 156.9863 | 1.5 | 1.84666 / 23.83 | element 1 |
| 2 | 81.6688 | 1 | air |  |
| 3 | 79.9629 | 10.95 | 1.603 / 65.42 | element 2 |
| 4 | -557.6591 | 0.1 | air |  |
| 5 | 71.5456 | 5.95 | 1.6968 / 55.48 | element 3 |
| 6 | 171.379 | d6 | air |  |
| 7 | 392.9948 | 1.2 | 1.7945 / 45.5 | element 4, asphere |
| 8 | 30.9447 | 7.1 | air |  |
| 9 | -1455.4522 | 0.9 | 1.835 / 42.97 | element 5 |
| 10 | 49.2595 | 4.4 | 1.84666 / 23.83 | element 6 |
| 11 | infinity | d11 | air |  |
| 12 | -48.0862 | 1 | 1.63854 / 55.48 | element 7 |
| 13 | 44.6394 | 3.5 | 1.84666 / 23.83 | element 8 |
| 14 | 155.2173 | d14 | air |  |
| 15 | infinity | 0.7 | air | stop |
| 16 | 60.8264 | 4.5 | 1.49782 / 82.52 | element 9 |
| 17 | -272.3116 | 0.1 | air |  |
| 18 | 65.4497 | 7.15 | 1.49782 / 82.52 | element 10 |
| 19 | -55.1048 | 1 | 1.835 / 42.97 | element 11 |
| 20 | -1055.9683 | d20 | air |  |
| 21 | 71.2343 | 3.55 | 1.6968 / 55.48 | element 12, asphere |
| 22 | -210.7443 | 9.1 | air |  |
| 23 | 81.1307 | 9 | 1.49782 / 82.52 | element 13 |
| 24 | -38.8014 | 0.1 | air |  |
| 25 | -173.2366 | 1 | 1.71736 / 29.5 | element 14 |
| 26 | 30.4812 | 5.9 | air |  |
| 27 | 104.6971 | 4.1 | 1.7552 / 27.53 | element 15 |
| 28 | -91.7624 | d28 | air |  |
| 29 | -37.8613 | 1 | 1.835 / 42.97 | element 16 |
| 30 | -59.9719 | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 4.4783 | 8.9796E-07 | -1.2039E-09 | 1.9784E-12 | -1.2591E-15 |
| 21 | -0.1199 | -4.7171E-06 | -2.8719E-09 | -9.2403E-13 | -9.8488E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.8 | mm | 0.115 | printed | Example 10 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | Example 10 in text.md |
| f_3 | focal length | position 3 | 140 | mm | 0.56 | printed | Example 10 in text.md |
| f_4 | focal length | position 4 | 194 | mm | 0.776 | printed | Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: the radius of surface 19 is printed as -52.1048 and taken as -55.1048. Then
  the printed focal length of the fourth group (79.2135) follows exactly, and all four focal lengths
  within 0.1 %.
- Misprint corrected: C10 (A10) of surface 7 is printed as -1.25910 x 10^-16 and taken as x 10^-15,
  the power of the sibling examples. The edge of the field at the wide end is then sharp within 0.03
  mm at f/5.6; as printed it misses by 1.6 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
