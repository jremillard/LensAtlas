# Miniature camera lens, 5 elements, 3.981 mm

- lens: US9207432B2/example-4
- source: US9207432B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.981
- f_number: 2.45
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging device
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 3.981 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.2048 | 0.515 | 1.544 / 55.9 | element 1, asphere |
| 2 | 20.00397 | 0.029 | air | asphere |
| 3 | infinity | 0.061 | air | stop |
| 4 | -17.86002 | 0.25 | 1.632 / 23.4 | element 2, asphere |
| 5 | 3.32476 | 0.325 | air | asphere |
| 6 | -4.99496 | 0.3 | 1.632 / 23.4 | element 3, asphere |
| 7 | -4.24492 | 0.58 | air | asphere |
| 8 | -2.17568 | 0.34 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.21147 | 0.25 | air | asphere |
| 10 | -10.09346 | 0.594 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.63382 | 0.3 | air | asphere |
| 12 | infinity | 0.25 | 1.517 / 64.2 |  |
| 13 | infinity | 0.463 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.9879454 | 2.8123464E-01 | -1.7250678E-01 | 4.3343214E-01 | -8.8304434E-01 | 1.0963824E+00 | -5.5194381E-01 |
| 2 | -21 | 3.0173843E-02 | -6.3408481E-02 | 1.9368589E-01 | -2.8772252E-01 | 6.5743947E-02 | 8.4596523E-02 |
| 4 | 8.9169807 | 8.8527938E-02 | -1.1055826E-01 | 5.6406006E-01 | -1.8857657E+00 | 3.0171977E+00 | -1.7312885E+00 |
| 5 | 9.000009 | 3.9010611E-02 | 4.3246178E-01 | -1.9985378E+00 | 5.5961516E+00 | -8.4253587E+00 | 5.9183141E+00 |
| 6 | 9 | -1.087011E-01 | -2.3259002E-01 | 3.9556537E-01 | -8.1733574E-01 | 7.1401496E-01 | -2.4860946E-01 |
| 7 | 7.5305416 | -3.0962616E-02 | -1.5311983E-01 | 3.060719E-01 | -4.9459461E-01 | 4.621798E-01 | -8.9160029E-02 |
| 8 | 1.4188533 | 3.9554427E-02 | 4.2027757E-01 | -7.8090848E-01 | 6.0490957E-01 | -2.4616608E-01 | 4.4979662E-02 |
| 9 | -6.0472742 | -2.0224009E-01 | 6.4140505E-01 | -7.3710927E-01 | 4.0458392E-01 | -1.083429E-01 | 1.1314658E-02 |
| 10 | -21.000007 | -1.004043E-01 | 2.5076903E-02 | 1.0169804E-02 | -5.5947636E-03 | 9.3761572E-04 | -5.5277131E-05 |
| 11 | -11.232233 | -7.4387761E-02 | 1.6854525E-02 | -3.7411057E-03 | 4.9755084E-04 | -4.3585879E-05 | 2.7995917E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.981 | mm | 0.0159 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.928 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
