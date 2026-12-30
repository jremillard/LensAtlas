# Zoom lens, 8 elements, 39 to 147 mm, f/4.08 to 9.1

- lens: US6002529A/embodiment-1
- source: US6002529A
- example: First Embodiment in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 147
- f_number: 4.08 to 9.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Minolta Co., Ltd. from the patent "Zoom lens system". It has 8 elements and 7
aspheric surfaces. The focal length is 39 to 147 mm at f/4.08 to 9.1. The table gives 3 positions.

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
- Field: image heights up to 21.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 | d13 | d17 |
|---|---|---|---|---|---|---|
| 1 | 39 | 4.08 | 2.743 | 12.135 | 19.929 | 9.001201 |
| 2 | 75.71 | 6.5 | 14.186 | 11.253 | 9.362 | 35.46112 |
| 3 | 147 | 9.1 | 28.805 | 3.5 | 2.5 | 64.40604 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.567 | 1.6 | 1.84666 / 23.82 | element 1 |
| 2 | 28.745 | 0.5 | air | asphere |
| 3 | 23.831 | 5 | 1.5168 / 64.2 | element 2 |
| 4 | 236.319 | d4 | air |  |
| 5 | -110.352 | 1.4 | 1.7545 / 51.57 | element 3, asphere |
| 6 | 13.192 | 0.7 | air | asphere |
| 7 | 13.699 | 4.1 | 1.7552 / 27.51 | element 4 |
| 8 | 35.482 | d8 | air | asphere |
| 9 | infinity | 2 | air | stop |
| 10 | 21.684 | 1.735 | 1.84666 / 23.82 | element 5 |
| 11 | 13.536 | 0.5 | air |  |
| 12 | 14.715 | 4.7 | 1.5817 / 69.75 | element 6 |
| 13 | -22.129 | d13 | air | asphere |
| 14 | -31.093 | 3.7 | 1.84666 / 23.82 | element 7, asphere |
| 15 | -21.416 | 3.3 | air | asphere |
| 16 | -13.53 | 1.302 | 1.7545 / 51.57 | element 8 |
| 17 | -85.253 | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0 | 1.3363144E-06 | 2.1696985E-09 | 4.1553071E-11 | -3.4709861E-13 | 9.4512789E-16 |
| 5 | 0 | 3.1911422E-05 | -3.1686841E-07 | 3.2534964E-10 | 1.9379817E-11 | -8.9500114E-14 |
| 6 | 0 | 4.8478486E-05 | -1.3860097E-07 | -1.3541664E-09 | -1.0651014E-11 | 8.3922453E-13 |
| 8 | 0 | -2.966202E-07 | -1.2655499E-07 | 4.335531E-09 | -3.3582316E-11 | -3.1881976E-13 |
| 13 | 0 | 1.9979329E-05 | -1.3203504E-07 | -2.0524511E-09 | 1.4136961E-10 | -1.5575803E-12 |
| 14 | 0 | 1.4324767E-05 | -3.5542636E-07 | 8.9405268E-09 | -5.0060441E-11 | 7.0672191E-14 |
| 15 | 0 | -2.1286721E-05 | -9.6822952E-08 | 1.278183E-09 | 2.4307208E-11 | -1.6466888E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | First Embodiment in text.md |
| f_2 | focal length | position 2 | 75.71 | mm | 0.303 | printed | First Embodiment in text.md |
| f_3 | focal length | position 3 | 147 | mm | 0.588 | printed | First Embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Field: calculated. The patent prints the back focal length at the wide end divided by half the
  picture diagonal, 0.42; with the back focal length of the table this is the picture of 35 mm film.
- The index of the last lens is printed as 1.84666 with the Abbe number 51.57. No such glass exists.
  Used here: 1.75450, the glass with 51.57 of the third lens. All three printed focal lengths then
  follow.
- The term A4 of surface 5 is printed as 0.13911422 x 10^-4. Used here: 0.31911422 x 10^-4 (two
  digits swapped). The printed values of Condition (7) for this surface follow only so (within 0.5
  %), and the rays come together only so.
- The table was read by an AI from the text of the patent and traced before it was taken.
