# Zoom lens, 13 elements, 30.895 to 147.828 mm, f/4.25 to 11.08

- lens: US5748383A/embodiment-4
- source: US5748383A
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 30.895 to 147.828
- f_number: 4.25 to 11.08
- half_field_deg: 35.78 to 8.12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 13
elements and one aspheric surface. The focal length is 30.895 to 147.828 mm at f/4.25 to 11.08, with
a half field of 35.78 to 8.12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d10 | d13 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 30.8947 | 4.25 | 35.78 | 0.6059 | 6.9291 | 3.5723 | 18.4427 | 7.67378 |
| 2 | 60.4706 | 6.84 | 19.08 | 10.4855 | 4.5354 | 2.8976 | 10.137 | 28.63707 |
| 3 | 147.8277 | 11.08 | 8.12 | 26.1501 | 1.8177 | 5.2106 | 1.8177 | 69.06404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 44.5313 | 5.4529 | 1.48749 / 70.45 | element 1 |
| 2 | -48.9895 | 1.3329 | 1.84666 / 23.83 | element 2 |
| 3 | -94.5796 | d3 | air |  |
| 4 | 25.0213 | 0.9694 | 1.6968 / 55.48 | element 3, asphere |
| 5 | 11.816 | 3.7959 | air |  |
| 6 | -50.3337 | 1.3329 | 1.835 / 42.97 | element 4 |
| 7 | 13.3518 | 2.7871 | 1.80518 / 25.46 | element 5 |
| 8 | 82.1339 | 0.1212 | air |  |
| 9 | 22.7845 | 1.9388 | 1.60342 / 38.02 | element 6 |
| 10 | 109.4243 | d10 | air |  |
| 11 | -114.0073 | 1.6965 | 1.835 / 42.97 | element 7 |
| 12 | -21.7264 | 0.9694 | air |  |
| 13 | infinity | d13 | air | stop |
| 14 | -13.539 | 0.9694 | 1.8061 / 33.27 | element 8 |
| 15 | 19.3508 | 3.0294 | 1.5168 / 64.2 | element 9 |
| 16 | -15.8192 | 0.1212 | air |  |
| 17 | 44.1555 | 2.9082 | 1.60738 / 56.71 | element 10 |
| 18 | -16.9571 | d18 | air |  |
| 19 | -68.1265 | 3.2718 | 1.76182 / 26.55 | element 11 |
| 20 | -21.937 | 0.4028 | air |  |
| 21 | -77.4049 | 1.2118 | 1.835 / 42.97 | element 12 |
| 22 | 302.933 | 5.156 | air |  |
| 23 | -14.583 | 1.4541 | 1.835 / 42.97 | element 13 |
| 24 | -134.763 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | -0.7552 | -3.58895E-05 | -1.58119E-08 | -2.36594E-09 | 9.68023E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 30.8947 | mm | 0.124 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 60.4706 | mm | 0.242 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 147.8277 | mm | 0.591 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.6737 | mm | 0.0307 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.6368 | mm | 0.115 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 69.064 | mm | 0.276 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
