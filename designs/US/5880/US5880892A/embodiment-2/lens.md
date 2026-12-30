# Zoom lens, 8 elements, 38.803 to 110.5025 mm, f/4.07 to 9.5

- lens: US5880892A/embodiment-2
- source: US5880892A
- example: Table 2, Embodiment 2 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.803 to 110.5025
- f_number: 4.07 to 9.5
- half_field_deg: 28.285 to 10.825
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length lens system". It has 8
elements and 3 aspheric surfaces. The focal length is 38.803 to 110.5025 mm at f/4.07 to 9.5, with a
half field of 28.285 to 10.825 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d13 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 38.803 | 4.07 | 28.285 | 2.6701 | 14.0396 | 0.6279 | 6.2782 |
| 2 | 62.7872 | 6 | 18.27 | 8.6645 | 7.2512 | 9.0954 | 13.9511 |
| 3 | 110.5025 | 9.5 | 10.825 | 14.7356 | 1.7946 | 23.3046 | 28.7785 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.623 | 4.3953 | 1.48749 / 70.45 | element 1 |
| 2 | -69.0932 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -136.2375 | d3 | air |  |
| 4 | -19.4865 | 1.2558 | 1.7725 / 49.61 | element 3, asphere |
| 5 | 67.5145 | 2.5116 | 1.53172 / 48.83 | element 4 |
| 6 | -60.4669 | 3.1395 | air |  |
| 7 | 27.6463 | 5.0233 | 1.48749 / 70.45 | element 5 |
| 8 | -14.3801 | 1.8837 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -81.7577 | 3.2651 | 1.58518 / 30.24 | element 6, asphere |
| 11 | -43.0504 | 5.473 | air |  |
| 12 | -11.892 | 1.507 | 1.7725 / 49.61 | element 7 |
| 13 | -47.8351 | d13 | air |  |
| 14 | -155.8237 | 1.2558 | 1.62041 / 60.35 | element 8 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -2.3284E-05 | -1.2577E-07 | -2.3789E-10 | 1.3228E-11 |
| 8 | 0 | 5.7157E-05 | 5.6192E-07 | -8.9851E-09 | 4.4291E-11 |
| 10 | 0 | 4.8605E-05 | 1.3267E-07 | 2.2118E-10 | 9.3828E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.803 | mm | 0.155 | printed | Table 2, Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.2782 | mm | 0.232818 | printed | Table 2, Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 62.7872 | mm | 0.251 | printed | Table 2, Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 13.9511 | mm | 0.3767232 | printed | Table 2, Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 110.5025 | mm | 0.442 | printed | Table 2, Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface | position 3 | 28.7785 | mm | 0.663015 | printed | Table 2, Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprints corrected, each proven by itself. The second glass is printed 1.84666 / 23.83 and taken
  as 1.86074 / 23.01: only so is the focal length of the first group 79.599, as printed (78.994
  otherwise).
- The glass of surface 7 is printed 1.83500 / 42.97 and taken as 1.48749 / 70.45. With it all three
  focal lengths and all three image distances agree with the printed ones within 0.001 mm; as
  printed the focal lengths are 9.8, 12.9 and 16.7.
- Radius 15 is printed -10000.0000 and taken as a plane: only so is the focal length of the last
  group -251.162, as printed (-255.151 otherwise).
- The term C_6 of surface 10 is printed 1.3267 without its power of ten and taken as 1.3267 x 10^-7.
  With it the light on the axis meets best at all positions.
- The table was read by an AI from the text of the patent and traced before it was taken.
