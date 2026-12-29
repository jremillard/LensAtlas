# Zoom lens, 12 elements, 30.909 to 147.793 mm, f/4.29 to 11.08

- lens: US5748383A/embodiment-2
- source: US5748383A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 30.909 to 147.793
- f_number: 4.29 to 11.08
- half_field_deg: 35.47 to 8.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 12
elements and 2 aspheric surfaces. The focal length is 30.909 to 147.793 mm at f/4.29 to 11.08, with
a half field of 35.47 to 8.15 degrees. The table gives 4 positions.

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
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d12 | d17 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.9085 | 4.29 | 35.47 | 0.6059 | 7.9183 | 3.5538 | 17.904 | 7.4449 |
| 2 | 60.5596 | 6.8 | 19.08 | 10.328 | 4.9246 | 3.318 | 9.958 | 27.82497 |
| 3 | 108.7492 | 10.11 | 11.02 | 18.3581 | 3.0855 | 3.2536 | 4.6131 | 56.29368 |
| 4 | 147.793 | 11.08 | 8.15 | 25.6688 | 1.8177 | 5.2106 | 1.8177 | 68.46858 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.7793 | 5.4529 | 1.48749 / 70.45 | element 1 |
| 2 | -57.2345 | 1.3329 | 1.84666 / 23.83 | element 2 |
| 3 | -125.1163 | d3 | air |  |
| 4 | -195.941 | 0.9694 | 1.8042 / 46.51 | element 3 |
| 5 | 13.2476 | 4.2412 | air |  |
| 6 | 18.8668 | 3.8776 | 1.71736 / 29.5 | element 4 |
| 7 | -49.1158 | 1.2118 | air |  |
| 8 | -37.2068 | 0.9694 | 1.835 / 42.97 | element 5 |
| 9 | 88.7773 | d9 | air |  |
| 10 | 329.7999 | 1.8176 | 1.62041 / 60.35 | element 6 |
| 11 | -23.9894 | 1.2118 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -16.446 | 3.0294 | 1.48749 / 70.45 | element 7 |
| 14 | -16.2558 | 0.9694 | 1.84666 / 23.83 | element 8 |
| 15 | -36.9396 | 0.1212 | air |  |
| 16 | 41.2706 | 2.4235 | 1.5168 / 64.2 | element 9, asphere |
| 17 | -15.1786 | d17 | air | asphere |
| 18 | -41.3062 | 3.0221 | 1.80518 / 25.46 | element 10 |
| 19 | -23.3882 | 1.2214 | air |  |
| 20 | -101.1149 | 1.2118 | 1.8042 / 46.51 | element 11 |
| 21 | 717.9226 | 5.4529 | air |  |
| 22 | -15.5913 | 1.4541 | 1.835 / 42.97 | element 12 |
| 23 | -100.8166 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 16 | 0 | -1.41981E-05 | 3.35268E-07 | -1.70549E-08 | 1.57922E-10 |
| 17 | 0 | 4.25633E-05 | 1.4173E-07 | -2.1656E-09 | -5.1087E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.9085 | mm | 0.124 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 60.5596 | mm | 0.242 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 108.7492 | mm | 0.435 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 147.793 | mm | 0.591 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.4454 | mm | 0.0298 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.8259 | mm | 0.111 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 56.296 | mm | 0.225 | printed | lens table of Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 68.473 | mm | 0.274 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
