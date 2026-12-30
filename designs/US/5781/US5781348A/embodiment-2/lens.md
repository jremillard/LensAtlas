# Zoom lens, 13 elements, 39 to 184.7 mm, f/4 to 11

- lens: US5781348A/embodiment-2
- source: US5781348A
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 39 to 184.7
- f_number: 4 to 11
- half_field_deg: 29.37 to 6.53
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens system". It has 13 elements and one
aspheric surface. The focal length is 39 to 184.7 mm at f/4 to 11, with a half field of 29.37 to
6.53 degrees. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d3 | d9 | d11 | d19 | d25 |
|---|---|---|---|---|---|---|---|---|
| 1 | 39 | 4 | 29.37 | 2.1456 | 5.1283 | 2.4445 | 18.2183 | 7.930853 |
| 2 | 75.72 | 6.3 | 15.42 | 13.9265 | 3.3381 | 4.2347 | 10.5213 | 27.822606 |
| 3 | 126.21 | 8.71 | 9.45 | 23.6373 | 2.4329 | 5.1399 | 5.4203 | 50.903003 |
| 4 | 184.7 | 11 | 6.53 | 30.4002 | 1.8932 | 5.6796 | 1.8932 | 74.726554 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 65.2395 | 4.039 | 1.48749 / 70.41 | element 1 |
| 2 | -43.6661 | 1.389 | 1.84666 / 23.83 | element 2 |
| 3 | -71.1881 | d3 | air |  |
| 4 | -39.3377 | 1.01 | 1.835 / 42.97 | element 3 |
| 5 | 21.928 | 0.884 | air |  |
| 6 | 18.9681 | 3.029 | 1.78472 / 25.7 | element 4 |
| 7 | -59.8735 | 0.757 | air |  |
| 8 | -21.9898 | 1.01 | 1.835 / 42.97 | element 5 |
| 9 | 2328.2941 | d9 | air |  |
| 10 | 351.985 | 2.146 | 1.5168 / 64.2 | element 6 |
| 11 | -20.2634 | d11 | air |  |
| 12 | infinity | 2.727 | air | stop |
| 13 | -40.8344 | 1.262 | 1.58518 / 30.24 | element 7, asphere |
| 14 | -63.1068 | 0.884 | air |  |
| 15 | 29.754 | 3.155 | 1.48749 / 70.41 | element 8 |
| 16 | -15.2696 | 1.01 | 1.84666 / 23.83 | element 9 |
| 17 | -25.6097 | 1.767 | air |  |
| 18 | -34.1715 | 1.641 | 1.49108 / 57.57 | element 10 |
| 19 | -25.8162 | d19 | air |  |
| 20 | -91.9033 | 3.282 | 1.84666 / 23.83 | element 11 |
| 21 | -25.0732 | 0.757 | air |  |
| 22 | -47.1652 | 1.262 | 1.835 / 42.97 | element 12 |
| 23 | 1154.6027 | 4.922 | air |  |
| 24 | -15.2572 | 1.515 | 1.835 / 42.97 | element 13 |
| 25 | -104.7092 | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -0.9968 | -2.09374E-05 | -5.62266E-08 | -3.18563E-10 | -7.24641E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.9381 | mm | 0.0318 | printed | lens table of Embodiment 2 in text.md |
| ih_1 | image height of the chief ray, magnitude | 29.37 deg, position 1 | 15 | mm | 0.3 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 75.72 | mm | 0.303 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.8415 | mm | 0.111 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 126.21 | mm | 0.505 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 50.9669 | mm | 0.204 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 184.7 | mm | 0.739 | printed | lens table of Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 74.901 | mm | 0.3 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih_1` (calculated 21.5517). The
  patent means something else, or the number was misread.
