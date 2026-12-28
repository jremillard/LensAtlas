# Zoom lens, 5 elements, 6.99 to 26.37 mm, f/4.21 to 7.57

- lens: US8917454B2/example-5
- source: US8917454B2
- example: Example 5, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 6.99 to 26.37
- f_number: 4.21 to 7.57
- half_field_deg: 32.71 to 8.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 5
elements and 8 aspheric surfaces. The focal length is 6.99 to 26.37 mm at f/4.21 to 7.57, with a
half field of 32.71 to 8.75 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d11 |
|---|---|---|---|---|---|
| 1 | 6.99 | 4.21 | 32.71 | 26.29 | 2.99 |
| 2 | 26.37 | 7.57 | 8.75 | 1.61 | 20.25 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 88.9654 | 1.5 | 1.53389 / 56 | element 1, asphere |
| 2 | 5.6 | 2.71 | air | asphere |
| 3 | 11.9711 | 1.8 | 1.63355 / 23.6 | element 2 |
| 4 | 20.9287 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 6.3063 | 3 | 1.53389 / 56 | element 3, asphere |
| 7 | -15.4394 | 0.18 | air |  |
| 8 | -31.9798 | 1.5 | 1.63355 / 23.6 | element 4, asphere |
| 9 | 14.48 | 3.72 | air | asphere |
| 10 | -10.1711 | 1.35 | 1.53389 / 56 | element 5, asphere |
| 11 | -8.2905 | d11 | air | asphere |
| 12 | infinity | 0.8 | 1.5168 / 64.2 |  |
| 13 | infinity | 9.15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.6459038 | 2.5104129E-03 | -7.0415771E-04 | 1.5823497E-04 | 2.7559544E-05 | -1.581334E-05 | -1.592893E-06 | 7.3272048E-07 |
| 2 | -0.1758076 | 1.415137E-04 | 2.0624822E-03 | -1.1145733E-03 | 4.0254908E-04 | -7.1962375E-05 | -2.352039E-06 | 8.5240067E-07 |
| 4 | -1.2421523 | 6.0020392E-04 | -1.3892203E-03 | 6.0734239E-04 | -1.3050292E-04 | -1.6197665E-06 | 3.9762768E-06 | -2.5073482E-08 |
| 6 | -5.9011996 | -4.418018E-04 | 3.9146992E-03 | -1.1975769E-03 | 2.7882909E-04 | 3.3116823E-05 | -8.8658298E-06 | -1.131212E-05 |
| 8 | -0.1791142 | 2.942967E-05 | 1.3812829E-05 | 1.014036E-03 | -4.226167E-04 | -1.3097041E-04 | 1.2648641E-05 | 3.8610882E-05 |
| 9 | -1.8011883 | -4.1561541E-04 | 2.0555216E-03 | 5.0218416E-04 | -4.9280593E-04 | -4.9799282E-05 | 2.7168745E-05 | 1.8776885E-05 |
| 10 | -2.4343674 | 1.1718057E-03 | -8.5544121E-04 | 9.3059624E-05 | -1.8515247E-05 | -2.3754525E-05 | -1.0943947E-05 | -2.0169207E-06 |
| 11 | -3.0125016 | 1.9371283E-03 | -1.5553318E-03 | 2.0610265E-04 | -8.4626843E-06 | -2.0399743E-05 | -4.9006527E-06 | 1.6088504E-06 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | 2.4298729E-08 | -1.7329718E-08 | 1.0647408E-09 |
| 2 | 7.0859091E-08 | 1.9252959E-08 | -4.6691124E-09 |
| 4 | -4.3710629E-08 | -1.2493929E-08 | 1.8655152E-09 |
| 6 | 2.7057187E-06 | 0 | 0 |
| 8 | -7.824584E-06 | 0 | 0 |
| 9 | -2.3382397E-06 | 0 | 0 |
| 10 | 4.895452E-06 | 0 | 0 |
| 11 | 1.473252E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.99 | mm | 0.028 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 26.37 | mm | 0.105 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
