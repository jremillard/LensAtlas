# Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.65 to 6.18

- lens: US7110187B2/embodiment-8
- source: US7110187B2
- example: Embodiment 8 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 29.4
- f_number: 2.65 to 6.18
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus using
the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.12 to 29.4 mm at f/2.65
to 6.18. The table gives 3 positions.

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
- Field: image heights up to 3.6.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 6.12 | 2.65 | 25.2 | 2.75 | 1.55 | 1.004666 |
| 2 | 16 | 4.12 | 6.33 | 11.52 | 3.41 | 1.013546 |
| 3 | 29.4 | 6.18 | 1.2 | 26.25 | 5.2 | 1.004764 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -61.9579 | 1.1 | 1.768 / 49.24 | element 1 |
| 2 | 7.5815 | 2.5 | air | asphere |
| 3 | 14.4505 | 2.1372 | 1.84666 / 23.78 | element 2 |
| 4 | 45.3315 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 13.8143 | 1.75 | 1.6935 / 53.2 | element 3, asphere |
| 7 | -283.9706 | 0.1 | air | asphere |
| 8 | 6.8697 | 2.794 | 1.48749 / 70.23 | element 4 |
| 9 | 36.8382 | 3.1 | 1.84666 / 23.78 | element 5 |
| 10 | 5.9376 | 2.9948 | air |  |
| 11 | 8.5549 | 2.9 | 1.8061 / 40.73 | element 6, asphere |
| 12 | 12.5272 | d12 | air |  |
| 13 | 34.1994 | 2.1173 | 1.58313 / 59.46 | element 7, asphere |
| 14 | -31.9012 | d14 | air | asphere |
| 15 | infinity | 0.95 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.21 | -2.0239E-04 | 5.1004E-07 | -7.9229E-08 | 4.0844E-10 |
| 6 | -14.9562 | 8.1913E-04 | -1.1768E-05 | 6.3499E-07 | 7.1785E-09 |
| 7 | -0.1019 | 1.7201E-04 | 1.3606E-05 | -2.6313E-07 | 3.2648E-08 |
| 11 | 0 | -2.657E-04 | -4.0829E-06 | -1.1997E-07 | 0 |
| 13 | 0 | -1.1368E-03 | 6.023E-05 | -7.5498E-07 | 1.6295E-08 |
| 14 | 0 | -1.3803E-03 | 8.3402E-05 | -1.8808E-06 | 4.7716E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | Embodiment 8 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Embodiment 8 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 8 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 1 is printed as -69.9579; -61.9579 is used: with this one digit all three
  focal lengths fit within 0.05 % and the image distance is constant, as printed the focal lengths
  are up to 1.4 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
