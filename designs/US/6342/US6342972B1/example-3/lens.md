# Zoom lens, 12 elements, 29.1 to 131.496 mm, f/4.515 to 12.536

- lens: US6342972B1/example-3
- source: US6342972B1
- example: Example 3, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 29.1 to 131.496
- f_number: 4.515 to 12.536
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Wide-angle zoom lens system". It has 12
elements and 6 aspheric surfaces. The focal length is 29.1 to 131.496 mm at f/4.515 to 12.536. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d12 | d17 | d22 |
|---|---|---|---|---|---|---|---|
| 1 | 29.1 | 4.515 | not given | 2 | 3.2736 | 9.3264 | 7.800375 |
| 2 | 61.999 | 6.639 | not given | 11.1634 | 1.5214 | 4.8147 | 28.473617 |
| 3 | 131.496 | 12.536 | not given | 14.8109 | 0.77 | 2.2023 | 73.626801 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -30.7103 | 1.55 | 1.497 / 81.54 | element 1 |
| 2 | -23.5661 | 0.1 | air | asphere |
| 3 | -26.2225 | 0.65 | 1.82999 / 27.68 | element 2 |
| 4 | 53.0653 | 1.55 | 1.80518 / 25.42 | element 3 |
| 5 | -69.6393 | 0.1 | air |  |
| 6 | 18.3768 | 1.8275 | 1.788 / 47.37 | element 4, asphere |
| 7 | 72.8696 | d7 | air |  |
| 8 | -19.196 | 1 | 1.801 / 34.97 | element 5 |
| 9 | 11.092 | 0.1768 | air |  |
| 10 | 11.1315 | 1.8863 | 1.7847 / 26.29 | element 6 |
| 11 | -33.8884 | 0.9949 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | 14.0262 | 2.6939 | 1.48749 / 70.23 | element 7 |
| 14 | -11.4252 | 0.1 | air | asphere |
| 15 | -9.8457 | 1 | 1.80518 / 25.42 | element 8 |
| 16 | -50.3429 | 2.1182 | 1.58267 / 46.42 | element 9 |
| 17 | -9.635 | d17 | air | asphere |
| 18 | -9.0516 | 1 | 1.6968 / 55.53 | element 10, asphere |
| 19 | -16.0034 | 3.2074 | 1.84666 / 23.78 | element 11 |
| 20 | -10.5537 | 0.2151 | air |  |
| 21 | -12.2393 | 1.2 | 1.741 / 52.64 | element 12, asphere |
| 22 | 110.4828 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 1.413E-06 | -2.4734E-07 | 4.6976E-09 | -2.8838E-11 |
| 6 | 0 | 3.032E-06 | -1.5313E-07 | 2.8908E-09 | -1.7181E-11 |
| 14 | 0 | -1.5581E-05 | 1.4199E-06 | -3.2394E-07 | 6.2247E-09 |
| 17 | 0 | 2.141E-04 | -1.1316E-06 | 1.7412E-07 | -2.351E-09 |
| 18 | 0 | 3.7883E-04 | -1.0046E-06 | 8.4849E-09 | -7.538E-11 |
| 21 | 0 | -1.4558E-04 | -3.1844E-07 | 1.248E-10 | 3.2167E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 29.1 | mm | 0.116 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 61.999 | mm | 0.248 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 131.496 | mm | 0.526 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.8 | mm | 0.05 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.471 | mm | 0.114 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 73.614 | mm | 0.294 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- In the text of the patent several numbers of this table lost a character: r6 and r16 are printed
  as r8 and r18, the index of surface 8 as 0.80100, and two Abbe numbers without their point (4737
  and 3497). Example 1 and Example 4 have the same glasses, 1.80100 / 34.97 and 1.78800 / 47.37.
