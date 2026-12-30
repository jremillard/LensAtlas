# Zoom lens, 11 elements, 39.5 to 100.8 mm, f/4.66 to 6.38

- lens: US4822152A/embodiment-4
- source: US4822152A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.5 to 100.8
- f_number: 4.66 to 6.38
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact high-vari-focal ratio zoom lens
system". It has 11 elements and 1 aspheric surface. The focal length is 39.5 to 100.8 mm at f/4.66
to 6.38. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d6 | d10 | d19 | d23 |
|---|---|---|---|---|---|---|
| 1 | 39.5 | 4.66 | 1.709 | 12.442 | 20.452 | 9.619795 |
| 2 | 63.94 | not given | 12.374 | 8.97 | 10.339 | 26.35472 |
| 3 | 100.8 | 6.38 | 17.912 | 5.302 | 2.027 | 53.02688 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 349.9503 | 1.5 | 1.80518 / 25.43 | element 1 |
| 2 | 42.193 | 1.0973 | air |  |
| 3 | 70.9524 | 3.57 | 1.63854 / 55.38 | element 2 |
| 4 | -382.0492 | 0.2 | air |  |
| 5 | 32.5644 | 4.5 | 1.54814 / 45.78 | element 3 |
| 6 | -220.5084 | d6 | air |  |
| 7 | -47.9514 | 1.2622 | 1.735 / 49.82 | element 4 |
| 8 | 16.4175 | 0.6324 | air |  |
| 9 | 18.1342 | 2.7671 | 1.80518 / 25.43 | element 5 |
| 10 | 60.365 | d10 | air | asphere |
| 11 | infinity | 2.35 | air | stop |
| 12 | -80.2003 | 2.6 | 1.62374 / 47.1 | element 6 |
| 13 | -23.3793 | 0.1624 | air |  |
| 14 | 18.1182 | 3.432 | 1.56873 / 63.16 | element 7 |
| 15 | -82.4988 | 0.8538 | air |  |
| 16 | -28.6287 | 1.6178 | 1.8061 / 33.27 | element 8 |
| 17 | 26.6319 | 2.1808 | air |  |
| 18 | 87.2734 | 3.2322 | 1.56873 / 63.16 | element 9 |
| 19 | -20.1861 | d19 | air |  |
| 20 | -38.1009 | 3.65 | 1.7495 / 35.27 | element 10 |
| 21 | -20.1587 | 2.9373 | air |  |
| 22 | -18.0802 | 1.6014 | 1.7725 / 49.66 | element 11 |
| 23 | 418.7028 | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | -2.0573E-07 | -1.7169E-08 | -1.6365E-11 | 4.4883E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.5 | mm | 0.158 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 100.8 | mm | 0.403 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text gives field angles of 63 to 23 degrees for the lens, half fields of about 31.5 to 11.5
  degrees. No number is printed for this example.
- The patent prints no focal length for the middle position.
- Check with real rays: at the printed F-numbers all light from the middle of the picture meets
  within 0.0052 mm of the axis, after refocusing.
- The table was read by an AI from the text of the patent and traced before it was taken.
