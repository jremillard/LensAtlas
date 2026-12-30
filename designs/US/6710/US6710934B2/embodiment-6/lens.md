# Zoom lens, 7 elements, 8.17 to 23.59 mm, f/2.82 to 5.03

- lens: US6710934B2/embodiment-6
- source: US6710934B2
- example: Sixth embodiment in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.17 to 23.59
- f_number: 2.82 to 5.03
- half_field_deg: 29.635 to 10.74
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Techwin Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and 4 aspheric surfaces. The focal length is 8.17 to 23.59 mm at f/2.82 to 5.03, with a
half field of 29.635 to 10.74 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 8.17 | 2.82 | 29.635 | 19.458 | 8.465 | 2.915 | 1.404359 |
| 2 | 15.73 | 3.87 | 15.985 | 6.717 | 16.752 | 2.87 | 1.399893 |
| 3 | 23.59 | 5.03 | 10.74 | 2.45 | 25.854 | 2.004 | 1.38989 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 1.5 | 1.7511 / 45.4 | element 1 |
| 2 | 6.685 | 2.53 | air | asphere |
| 3 | 12.19 | 2.33 | 1.8052 / 25.5 | element 2 |
| 4 | 36.19 | d4 | air |  |
| 5 | infinity | 0.62 | air | stop |
| 6 | 10.092 | 3.4 | 1.5145 / 63.1 | element 3, asphere |
| 7 | -13.017 | 0.32 | air | asphere |
| 8 | 16.592 | 2.21 | 1.835 / 43 | element 4 |
| 9 | -7.811 | 0.6 | 1.6727 / 32.2 | element 5 |
| 10 | 5.555 | d10 | air |  |
| 11 | 21.143 | 2.54 | 1.5145 / 63.1 | element 6 |
| 12 | -57.885 | d12 | air | asphere |
| 13 | infinity | 3 | 1.5168 / 64.2 | element 7 |
| 14 | infinity | d14 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.608787 | -3.87634E-05 | 4.17507E-07 | -2.34979E-08 | 8.86247E-11 |
| 6 | -4.399275 | -1.48111E-04 | -1.66945E-05 | -6.30067E-07 | 3.56648E-10 |
| 7 | 1.661785 | -7.80982E-05 | -7.39383E-06 | -5.74547E-07 | 1.07518E-08 |
| 12 | 29.76366 | 5.61824E-05 | -4.43075E-06 | 1.63025E-07 | -2.25716E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.17 | mm | 0.0327 | printed | Sixth embodiment in text.md |
| f_2 | focal length | position 2 | 15.73 | mm | 0.0629 | printed | Sixth embodiment in text.md |
| f_3 | focal length | position 3 | 23.59 | mm | 0.0944 | printed | Sixth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A8 of surface 6 is printed as -06.30067E-06, read as -0.630067E-06.
- The table was read by an AI from the text of the patent and traced before it was taken.
