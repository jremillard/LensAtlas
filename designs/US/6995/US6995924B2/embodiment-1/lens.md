# Zoom lens, 6 elements, 3.8 to 13.8 mm, f/2.5 to 5.2

- lens: US6995924B2/embodiment-1
- source: US6995924B2
- example: Table 1, Embodiment 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.8 to 13.8
- f_number: 2.5 to 5.2
- half_field_deg: 43.2 to 13
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens". It has 6 elements and 6 aspheric
surfaces. The focal length is 3.8 to 13.8 mm at f/2.5 to 5.2, with a half field of 43.2 to 13
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d14 |
|---|---|---|---|---|---|---|
| 1 | 3.8 | 2.5 | 43.2 | 16.93 | 4.3 | 0.02425735 |
| 2 | 8.8 | not given | not given | 5.79 | 12.2 | 0.03538412 |
| 3 | 13.8 | 5.2 | 13 | 2.78 | 20 | 0.06569063 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.75512 / 45.6 | element 1, asphere |
| 2 | 4.8999 | 3.49 | air | asphere |
| 3 | 9.1536 | 2.5 | 1.92286 / 18.9 | element 2 |
| 4 | 13.5419 | d4 | air |  |
| 5 | infinity | 0.4 | air | stop |
| 6 | 5.7991 | 4 | 1.713 / 53.8 | element 3 |
| 7 | -17.8297 | 0.7 | 1.84666 / 23.8 | element 4 |
| 8 | 8.1732 | 0.1 | air |  |
| 9 | 6.5615 | 1.88 | 1.68893 / 31.1 | element 5, asphere |
| 10 | 14.8262 | d10 | air | asphere |
| 11 | 15.4501 | 2 | 1.58913 / 61.2 | element 6, asphere |
| 12 | -25.0078 | 3.35 | air | asphere |
| 13 | infinity | 1 | 1.5168 / 64.2 | plane plate |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | -2.5605 | 3.5296E-04 | 1.2854E-03 | -3.8582E-04 | -1.777E-05 | 2.6062E-05 | -4.9102E-06 | 3.9405E-07 | -1.2011E-08 |
| 2 | -2.8708 | -1.075E-04 | 4.7249E-03 | -8.8856E-04 | -9.2004E-06 | 2.314E-05 | 1.4295E-07 | -6.4772E-07 | 5.3449E-08 |
| 9 | -6.1774 | 0 | 2.4769E-03 | 0 | -1.0601E-04 | 0 | 1.4997E-06 | 0 | -3.3937E-07 |
| 10 | -1.4707 | 0 | 2.2884E-03 | 0 | 7.3491E-05 | 0 | -8.3428E-08 | 0 | -2.4361E-07 |
| 11 | -0.25923 | 1.144E-03 | 5.4594E-04 | -8.3878E-05 | 7.3456E-05 | 3.3985E-07 | -7.9254E-07 | -3.9032E-08 | 3.7778E-08 |
| 12 | -1.14727 | 2.7941E-03 | 1.2056E-04 | 2.8572E-04 | 3.2841E-06 | -6.2274E-07 | 2.1747E-06 | 5.6464E-08 | -3.0051E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.8 | mm | 0.045 | printed | Table 1, Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 8.8 | mm | 0.045 | printed | Table 1, Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 13.8 | mm | 0.045 | printed | Table 1, Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The printed focal lengths are rounded: the table gives 3.76, 8.79 and 13.75. The image stays at
  the last plane surface within 0.07 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
