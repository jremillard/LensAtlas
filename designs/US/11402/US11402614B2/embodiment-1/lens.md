# Miniature camera lens, 6 elements, 3.114 mm, f/2.2

- lens: US11402614B2/embodiment-1
- source: US11402614B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.114
- f_number: 2.2
- half_field_deg: 38.02
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens". It
has 6 elements and 12 aspheric surfaces. The focal length is 3.114 mm at f/2.2, with a half field of
38.02 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.218 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 38.02 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.168 | 0.595 | 1.5444 / 56.06 | element 1, asphere |
| 2 | -44.85 | 0.068 | air | asphere |
| 3 | -10.307 | 0.199 | 2.6 / 19.24 | element 2, asphere |
| 4 | 5.003 | 0.157 | air | asphere |
| 5 | -3397.361 | 0.173 | 1.615 / 25.96 | element 3, asphere |
| 6 | -10257.95 | 0.201 | air | asphere |
| 7 | 2.928 | 0.166 | 1.6497 / 21.45 | element 4, asphere |
| 8 | -3703.468 | 0.288 | air | asphere |
| 9 | 2.807 | 0.357 | 1.5444 / 56.06 | element 5, asphere |
| 10 | -7.557 | 0.592 | air | asphere |
| 11 | -3.435 | 0.332 | 1.5352 / 56.11 | element 6, asphere |
| 12 | 1.656 | 0.2 | air | asphere |
| 13 | infinity | 0.11 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.336 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.75312 | 0.00665065 | 0.141552541 | -0.443243015 | 0.765974725 | -0.726875719 | 0.359784795 | -0.077063516 | -0.00458131 | 0.003829661 |
| 2 | -9.9992E+39 | -0.09790299 | 0.888040337 | -2.792881412 | 3.786462687 | -1.663721001 | -1.278263263 | 1.746875492 | -0.704610087 | 0.097731063 |
| 3 | 99 | 0.100936334 | 0.059466903 | -0.811533211 | 1.787799272 | -1.925581009 | 1.174121013 | -0.347123189 | -0.014288957 | 0.025408101 |
| 4 | 22.031 | -0.087929994 | 1.145759063 | -5.0615705 | 13.45732215 | -23.34702255 | 26.61907028 | -19.12516108 | 7.819551917 | -1.381620072 |
| 5 | 4200 | 0.205359083 | -2.004067232 | 7.857311858 | -18.16389746 | 26.83867058 | -25.77041147 | 15.56287994 | -5.365135299 | 0.804593131 |
| 6 | -1202.9 | 0.336946978 | -4.614509167 | 21.78260336 | -58.75285444 | 97.88512745 | -101.9921804 | 64.42639388 | -22.494848 | 3.326538419 |
| 7 | -143.07 | -0.67118627 | 3.728205753 | -14.36197173 | 32.57974263 | -45.76538769 | 40.18784238 | -21.42799833 | 6.324007639 | -0.790194318 |
| 8 | 1.4987E+07 | -0.314178129 | 0.052275713 | 0.228184742 | -0.579014751 | 0.497876187 | -0.101045472 | -0.05868208 | 0.028090908 | -0.00313377 |
| 9 | -6.9091 | -0.354145577 | 0.307806255 | -0.467857624 | 0.464926828 | -0.287705667 | 0.136932326 | -0.047664185 | 0.009699121 | -8.22536E-04 |
| 10 | 3.7536 | 0.100024838 | -0.787729035 | 1.670548788 | -1.880794 | 1.212739977 | -0.448998769 | 0.088864029 | -0.00743 | 5.4E-05 |
| 11 | -0.34257 | -2.447632758 | 5.233377588 | -5.746007954 | 4.149506591 | -2.08 | 0.724 | -0.165 | 0.0223 | -0.00134 |
| 12 | -9.4492 | -4.54045601 | 13.69830754 | -19.47062514 | 7.630104675 | 14.6 | -23 | 13.4 | -3.26 | 0.185 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.114 | mm | 0.0125 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- **Doubtful: the aspheric terms.** With the printed numbers rays do not meet in a sharp point at
  the printed F-number. One of the terms is probably misprinted, but no single change was proven.
  The numbers are as printed.
