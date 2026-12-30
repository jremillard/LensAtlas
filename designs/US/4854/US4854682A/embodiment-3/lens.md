# Zoom lens, 12 elements, 39.31 to 101.13 mm, f/4.5 to 6.28

- lens: US4854682A/embodiment-3
- source: US4854682A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.31 to 101.13
- f_number: 4.5 to 6.28
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high vari-focal ratio zoom lens
system". It has 12 elements and 2 aspheric surfaces. The focal length is 39.31 to 101.13 mm at f/4.5
to 6.28. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d21 | d25 |
|---|---|---|---|---|---|
| 1 | 39.31 | 4.5 | 2.789 | 16.795 | 9.999649 |
| 2 | 62.88 | not given | 10.625 | 8.959 | 27.1908 |
| 3 | 101.13 | 6.28 | 16.76 | 2.824 | 53.38064 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 513.356 | 1.65 | 1.8554 / 36.6 | element 1 |
| 2 | 31.7925 | 1.1 | air |  |
| 3 | 44.9038 | 3.48 | 1.61272 / 58.75 | element 2 |
| 4 | 731.3631 | 0.2 | air |  |
| 5 | 27.9426 | 5.1985 | 1.56873 / 63.16 | element 3 |
| 6 | -101.7828 | d6 | air |  |
| 7 | -33.1022 | 1.6 | 1.7859 / 44.18 | element 4 |
| 8 | 24.2951 | 0.6406 | air |  |
| 9 | 30.1943 | 2.6079 | 1.78472 / 25.68 | element 5, asphere |
| 10 | -66.5863 | 1.9802 | air |  |
| 11 | -40.211 | 2 | 1.691 / 54.84 | element 6 |
| 12 | -59.9299 | 4.5307 | air |  |
| 13 | infinity | 3.6596 | air | stop |
| 14 | -120.2869 | 2.8357 | 1.65128 / 38.25 | element 7 |
| 15 | -30.008 | 0.3311 | air |  |
| 16 | 36.7943 | 3.9213 | 1.61484 / 51.17 | element 8 |
| 17 | -32.7555 | 1.0764 | air |  |
| 18 | -20.3083 | 1.5365 | 1.74 / 28.29 | element 9 |
| 19 | 30.6552 | 1.0875 | air |  |
| 20 | 38.7742 | 4.0885 | 1.61272 / 58.75 | element 10 |
| 21 | -20.4332 | d21 | air |  |
| 22 | -31.3185 | 3.6788 | 1.78472 / 25.68 | element 11, asphere |
| 23 | -18.181 | 1.6503 | air |  |
| 24 | -16.2922 | 1.7821 | 1.7725 / 49.66 | element 12 |
| 25 | 125.1181 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | 2.2698E-06 | 6.3356E-09 | 5.7551E-10 | -1.4016E-11 |
| 22 | 0 | 5.1371E-06 | 2.5597E-08 | -1.8476E-10 | 9.1085E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.31 | mm | 0.157 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 62.88 | mm | 0.252 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 101.13 | mm | 0.405 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints d7 = 11.6000 mm. It is 1.6000 mm: with it all three printed focal lengths follow
  within 0.1 %, as printed they are 3 to 6 % too short.
- The table was read by an AI from the text of the patent and traced before it was taken.
