# Zoom lens, 8 elements, 39.1 to 116.4 mm, f/3.62 to 10.06

- lens: US5528429A/embodiment-5
- source: US5528429A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.1 to 116.4
- f_number: 3.62 to 10.06
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Camara Kabushiki Kaisha from the patent "High-magnification zoom lens
system". It has 8 elements and 4 aspheric surfaces. The focal length is 39.1 to 116.4 mm at f/3.62
to 10.06. The table gives 3 positions.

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
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d13 | d17 |
|---|---|---|---|---|---|
| 1 | 39.1 | 3.62 | 1.5 | 10.886 | 8.000277 |
| 2 | 55 | 4.95 | 5.212 | 7.174 | 18.21979 |
| 3 | 116.4 | 10.06 | 10.311 | 2.074 | 57.53619 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -19.626 | 1.5 | 1.8075 / 35.43 | element 1 |
| 2 | -32.104 | 1 | air |  |
| 3 | 143.565 | 2 | 1.5168 / 64.2 | element 2, asphere |
| 4 | -29.168 | d4 | air |  |
| 5 | 28.367 | 4.247 | 1.54072 / 47.22 | element 3 |
| 6 | 253.548 | 0.845 | air |  |
| 7 | -69.892 | 3.168 | 1.805 / 40.97 | element 4 |
| 8 | 121.833 | 2.5 | air |  |
| 9 | infinity | 2.6 | air | stop |
| 10 | -135.135 | 2.173 | 1.584 / 31 | element 5, asphere |
| 11 | -82.95 | 3.027 | air |  |
| 12 | 67.09 | 4.932 | 1.4931 / 83.58 | element 6 |
| 13 | -19.492 | d13 | air |  |
| 14 | -35.497 | 2.335 | 1.5834 / 30.23 | element 7, asphere |
| 15 | -23.461 | 3.211 | air | asphere |
| 16 | -12.629 | 1 | 1.7725 / 49.77 | element 8 |
| 17 | 829.579 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | 0 | 0 | 1.8053E-06 | 0 | 3.7365E-07 | 0 | -1.2463E-08 | 0 | 1.8326E-10 | 0 | -9.6454E-13 | 0 | 0 | 0 | 0 |
| 10 | 0 | 0 | -3.8629E-05 | 0 | -6.5195E-07 | 0 | 9.8473E-09 | 0 | -6.2355E-12 | 0 | -1.4515E-13 | 0 | 0 | 0 | 0 |
| 14 | 0 | -4.9848E-04 | 2.4903E-04 | -4.1162E-05 | 4.4818E-06 | 8.1797E-08 | -5.1475E-08 | -4.2511E-10 | 3.517E-10 | 7.9128E-12 | -1.8239E-12 | 6.0303E-16 | 6.4064E-16 | 1.0109E-16 | 1.1619E-17 |
| 15 | 0 | -4.9448E-04 | 1.331E-04 | -1.2134E-05 | -7.4522E-07 | 3.9796E-08 | 3.1759E-08 | -6.6232E-09 | 1.9651E-10 | 3.0611E-11 | -1.6945E-12 | -1.5678E-15 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.1 | mm | 0.156 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 55 | mm | 0.22 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 116.4 | mm | 0.466 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The term A6 of surface 14 is printed as 0.54818 x 10^-5. With 0.44818 x 10^-5, one digit changed,
  it is like that of the same surface in Embodiments 4, 7 and 8 (0.445 to 0.450), and at the long
  end the rays at the edge of the beam meet within 0.7 mm instead of 5.5 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
