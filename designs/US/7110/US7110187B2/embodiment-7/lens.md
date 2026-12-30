# Zoom lens, 7 elements, 6.12 to 29.4 mm, f/2.57 to 6.08

- lens: US7110187B2/embodiment-7
- source: US7110187B2
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.12 to 29.4
- f_number: 2.57 to 6.08
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus using
the same". It has 7 elements and 5 aspheric surfaces. The focal length is 6.12 to 29.4 mm at f/2.57
to 6.08. The table gives 3 positions.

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
| 1 | 6.12 | 2.57 | 25.93 | 4.23 | 1.55 | 1.002032 |
| 2 | 16 | 3.98 | 5.98 | 12.53 | 4.04 | 1.006864 |
| 3 | 29.4 | 6.08 | 1 | 28.27 | 4.79 | 1.006237 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -69.8941 | 1.3 | 1.8061 / 40.73 | element 1 |
| 2 | 7.269 | 2.5479 | air | asphere |
| 3 | 15.1334 | 2.3332 | 1.84666 / 23.78 | element 2 |
| 4 | 96.7893 | d4 | air |  |
| 5 | infinity | 0.8 | air | stop |
| 6 | 13.2514 | 2.1225 | 1.58913 / 61.25 | element 3, asphere |
| 7 | -31.862 | 0.3846 | air | asphere |
| 8 | 8.126 | 3.5 | 1.6779 / 55.34 | element 4 |
| 9 | -28.9813 | 2 | 1.90366 / 31.31 | element 5 |
| 10 | 5.3172 | 1.2001 | air |  |
| 11 | 14.3446 | 2.6 | 1.72 / 46.2 | element 6 |
| 12 | 151.6777 | d12 | air |  |
| 13 | 10.845 | 2.0893 | 1.497 / 81.61 | element 7, asphere |
| 14 | 32.1577 | d14 | air | asphere |
| 15 | infinity | 0.95 | 1.54771 / 62.84 | plate |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 | plate |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.21 | -2.446E-04 | -1.3274E-07 | -8.1816E-08 | 3.3658E-10 |
| 6 | -14.9562 | 5.8396E-04 | -3.6513E-05 | 1.3443E-06 | -5.2218E-08 |
| 7 | -0.1019 | -2.0316E-04 | -8.9653E-06 | 3.2982E-07 | -2.9683E-08 |
| 13 | 0 | -6.9496E-04 | 4.8793E-05 | -1.2248E-06 | 1.9803E-08 |
| 14 | 0 | -1.0925E-03 | 7.4952E-05 | -1.9895E-06 | 3.1831E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.12 | mm | 0.0245 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 16 | mm | 0.064 | printed | Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 29.4 | mm | 0.118 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The index of the first lens is printed as 1.86100; 1.80610 is used: it is the index of the glass
  with the printed Abbe number 40.73 (as in embodiments 2 and 8), and with it all three focal
  lengths and a constant image distance fit.
- The table was read by an AI from the text of the patent and traced before it was taken.
