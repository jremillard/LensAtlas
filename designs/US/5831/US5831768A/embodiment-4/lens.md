# Zoom lens, 13 elements, 38.805 to 146.931 mm, f/3.96

- lens: US5831768A/embodiment-4
- source: US5831768A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.805 to 146.931
- f_number: 3.96
- half_field_deg: 29.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens capable of shifting an image". It has 13
elements and 2 aspheric surfaces. The focal length is 38.805 to 146.931 mm at f/3.96, with a half
field of 29.06 degrees. The table gives 3 positions.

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
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8048 | 3.96 | 29.06 | 2.1349 | 4.3709 | 2.5361 | 16.9404 | 9.300422 |
| 2 | 75.3492 | 3.96 | not given | 12.8945 | 2.6213 | 4.2857 | 8.9927 | 31.446108 |
| 3 | 146.9313 | 3.96 | not given | 26.2437 | 1.2558 | 5.6512 | 2.7628 | 65.235016 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 76.2241 | 4.019 | 1.5186 / 69.98 | element 1 |
| 2 | -47.4746 | 1.381 | 1.86074 / 23.01 | element 2 |
| 3 | -76.6896 | d3 | air |  |
| 4 | -53.5482 | 1.13 | 1.79668 / 45.37 | element 3 |
| 5 | 19.168 | 0.88 | air |  |
| 6 | 16.8235 | 2.763 | 1.78472 / 25.8 | element 4 |
| 7 | -509.2328 | 1.005 | air |  |
| 8 | -18.6135 | 1.13 | 1.79668 / 45.37 | element 5 |
| 9 | -86.4849 | d9 | air |  |
| 10 | -556.1586 | 2.135 | 1.5186 / 69.98 | element 6 |
| 11 | -19.2038 | d11 | air |  |
| 12 | infinity | 2.26 | air | stop |
| 13 | 881.8165 | 1.256 | 1.58518 / 30.24 | element 7, asphere |
| 14 | 138.4036 | 0.628 | air |  |
| 15 | 30.5374 | 3.767 | 1.48749 / 70.41 | element 8 |
| 16 | -13.9471 | 1.256 | 1.86074 / 23.01 | element 9 |
| 17 | -22.5167 | 0.628 | air |  |
| 18 | -46.0998 | 1.633 | 1.49108 / 57.57 | element 10, asphere |
| 19 | -33.9488 | d19 | air |  |
| 20 | -81.3711 | 3.391 | 1.80518 / 25.35 | element 11 |
| 21 | -22.5435 | 0.251 | air |  |
| 22 | -45.3352 | 1.256 | 1.84042 / 43.35 | element 12 |
| 23 | -152.1781 | 4.144 | air |  |
| 24 | -14.9528 | 1.507 | 1.77279 / 49.45 | element 13 |
| 25 | 1174.6127 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | 0 | -3.797E-05 | 8.728E-09 | -3.8696E-09 | 1.8028E-11 |
| 18 | 0 | 2.3231E-05 | -1.4367E-07 | 4.9064E-09 | -4.0009E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8048 | mm | 0.155 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 9.3026 | mm | 0.0372 | printed | lens table of Embodiment 4 in text.md |
| ih_1 | image height of the chief ray, magnitude | 29.06 deg, position 1 | 15 | mm | 0.3 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 75.3492 | mm | 0.301 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 31.4511 | mm | 0.126 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 146.9313 | mm | 0.588 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 65.2447 | mm | 0.261 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 21.5981). The
  patent means something else, or the number was misread.
