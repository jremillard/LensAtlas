# Zoom lens, 10 elements, 8.71 to 48.3 mm, f/2.89 to 3.05

- lens: US6317272B1/embodiment-2
- source: US6317272B1
- example: Embodiment 2, tables 3 and 4, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.71 to 48.3
- f_number: 2.89 to 3.05
- half_field_deg: 31.1 to 5.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Fuji Photo Optical Co., Ltd. from the patent "Zoom lens". It has 10 elements and 2
aspheric surfaces. The focal length is 8.71 to 48.3 mm at f/2.89 to 3.05, with a half field of 31.1
to 5.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d18 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 8.71 | 2.89 | 31.1 | 1.018 | 19 | 8.382 | 17.047 | 0.0002379957 |
| 2 | 21.8 | not given | not given | 11.283 | 8.735 | 4.61 | 20.819 | -0.0001936518 |
| 3 | 48.3 | 3.05 | 5.5 | 18.104 | 1.913 | 5.179 | 20.25 | 0.0005614138 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.7836 | 1.5 | 1.84666 / 23.8 | element 1 |
| 2 | 30.4741 | 6.26378 | 1.713 / 53.9 | element 2 |
| 3 | -334.4146 | 0.1 | air |  |
| 4 | 24.5563 | 4.48721 | 1.56384 / 60.7 | element 3 |
| 5 | 73.185 | d5 | air |  |
| 6 | infinity | 1 | 1.883 / 40.8 | element 4 |
| 7 | 8.6943 | 4.28294 | air |  |
| 8 | -20.1897 | 1.01 | 1.48749 / 70.4 | element 5 |
| 9 | 10.7502 | 2.80068 | 1.84666 / 23.8 | element 6 |
| 10 | 41.0292 | d10 | air |  |
| 11 | infinity | 1.5 | air | stop |
| 12 | 17.3999 | 2.13607 | 1.5176 / 63.5 | element 7, asphere |
| 13 | -135.4775 | d13 | air |  |
| 14 | 13.7563 | 1.8 | 1.84666 / 23.8 | element 8 |
| 15 | 7.6818 | 3.32979 | 1.48749 / 70.4 | element 9 |
| 16 | -24.1785 | 1.24776 | air |  |
| 17 | -8.2249 | 1.87795 | 1.5176 / 63.5 | element 10 |
| 18 | -7.7694 | d18 | air | asphere |
| 19 | infinity | 1.2 | 1.5168 / 64.2 | cover glass |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -0.3467969725 | -3.506050826E-05 | -4.251705791E-07 | 2.094701593E-08 | -4.742574727E-10 |
| 18 | -0.2486252932 | 4.953224677E-05 | -7.859310777E-07 | 6.897117528E-09 | -4.599956246E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.71 | mm | 0.0348 | printed | Embodiment 2, tables 3 and 4, in text.md |
| f_2 | focal length | position 2 | 21.8 | mm | 0.0872 | printed | Embodiment 2, tables 3 and 4, in text.md |
| f_3 | focal length | position 3 | 48.3 | mm | 0.193 | printed | Embodiment 2, tables 3 and 4, in text.md |
| total | distance from surface 1 to the paraxial image | position 1 | 80 | mm | 0.06 | printed | text below the table, in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- **Misprint corrected:** the term of power 6 of surface 18 is printed as -0.7859310777 x 10^-5.
  With 10^-6 the picture on the axis is sharp at both ends (0.03 instead of 1 and 2 mm); embodiments
  1 and 3 print -1.4 x 10^-6.
- The table of the aspheric terms calls them A_2 to A_5. The formula in the text shows that they
  belong to the powers 4, 6, 8 and 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
