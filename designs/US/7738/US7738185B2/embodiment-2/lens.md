# Zoom lens, 16 elements, 1 to 21.057 mm, f/1.65 to 2.88

- lens: US7738185B2/embodiment-2
- source: US7738185B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 21.057
- f_number: 1.65 to 2.88
- half_field_deg: 30.16 to 1.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 16
elements and 2 aspheric surfaces. The focal length is 1 to 21.057 mm at f/1.65 to 2.88, with a half
field of 30.16 to 1.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d14 | d23 | d28 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 30.155 | 0.184 | 9.457 | 1.686 | 0.586 | 0.566692 |
| 2 | 8.86 | 2.18 | 3.57 | 7.703 | 1.938 | 0.7 | 1.572 | 0.56673 |
| 3 | 21.057 | 2.88 | 1.495 | 9.029 | 0.612 | 2.017 | 0.255 | 0.568395 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.2087 | 0.49 | 1.84666 / 23.8 | element 1 |
| 2 | 14.7706 | 1.469 | 1.497 / 81.6 | element 2 |
| 3 | -114.526 | 0.049 | air |  |
| 4 | 12.5245 | 0.876 | 1.497 / 81.6 | element 3 |
| 5 | 54.2087 | 0.049 | air |  |
| 6 | 8.8958 | 0.837 | 1.497 / 81.6 | element 4 |
| 7 | 20.8989 | d7 | air |  |
| 8 | 18.3065 | 0.171 | 1.755 / 52.3 | element 5 |
| 9 | 1.9052 | 0.938 | air |  |
| 10 | -11.0709 | 0.147 | 1.883 / 40.8 | element 6 |
| 11 | 8.8367 | 0.049 | air |  |
| 12 | 3.2037 | 1.178 | 1.7552 / 27.5 | element 7 |
| 13 | -3.1296 | 0.147 | 1.883 / 40.8 | element 8 |
| 14 | 10.0915 | d14 | air |  |
| 15 | infinity | 1.263 | air | stop |
| 16 | -4.2208 | 0.147 | 1.7552 / 27.5 | element 9 |
| 17 | 7.7645 | 0.495 | 1.92286 / 18.9 | element 10 |
| 18 | -9.9555 | 0.147 | air |  |
| 19 | 12.1878 | 1.202 | 1.58913 / 61.3 | element 11, asphere |
| 20 | -2.6827 | 0.208 | 1.801 / 35 | element 12 |
| 21 | -11.7616 | 0.073 | air |  |
| 22 | 143.7374 | 1.155 | 1.497 / 81.6 | element 13 |
| 23 | -4.093 | d23 | air |  |
| 24 | 6.385 | 1.224 | 1.6935 / 53.3 | element 14, asphere |
| 25 | 82.9604 | 0.122 | air |  |
| 26 | 6.0637 | 0.147 | 1.84666 / 23.8 | element 15 |
| 27 | 3.3544 | 1.102 | 1.48749 / 70.4 | element 16 |
| 28 | 48.9615 | d28 | air |  |
| 29 | infinity | 3.807 | 1.5168 / 64.2 |  |
| 30 | infinity | d30 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 19 | -0.160601 | -2.1893E-03 | -9.85084E-05 | 1.45786E-05 | -2.15771E-06 |
| 24 | -0.658853 | -4.57647E-04 | -1.05701E-05 | 6.2499E-06 | -5.87955E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.567 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 8.86 | mm | 0.0354 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.567 | mm | 0.006 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 21.057 | mm | 0.0842 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.567 | mm | 0.0105 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
