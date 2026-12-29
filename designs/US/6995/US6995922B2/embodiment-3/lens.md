# Zoom lens, 9 elements, 4.031 to 8.316 mm, f/2.86 to 3.83

- lens: US6995922B2/embodiment-3
- source: US6995922B2
- example: Embodiment 3, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.031 to 8.316
- f_number: 2.86 to 3.83
- half_field_deg: 10
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 9 elements and 6 aspheric surfaces. The focal length is 4.031 to 8.316 mm
at f/2.86 to 3.83, with a half field of 10 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.0308 | 2.86 | 10 | 0.97877 | 8.08267 | 6.98154 | 2.33475 | -0.000218 |
| 2 | 6.44337 | 3.5064 | not given | 4.88617 | 4.1396 | 4.99531 | 4.3565 | -0.03569 |
| 3 | 10.75208 | 4.3811 | not given | 7.54335 | 1.54359 | 1.58245 | 7.70831 | 0.025354 |
| 4 | 5.0436 | 3.1431 | not given | 3.03191 | 6.02102 | 6.13474 | 3.19006 | -0.008777 |
| 5 | 8.31583 | 3.8306 | not given | 6.66777 | 2.38741 | 3.71309 | 5.60946 | -0.006606 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.315 | 8.8552 | 1.84666 / 23.78 | element 1, asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 13.0658 | 2.5 | 1.834 / 37.16 | element 2, asphere |
| 4 | -27.9677 | d4 | air |  |
| 5 | -7.2074 | 0.8 | 1.7432 / 49.34 | element 3, asphere |
| 6 | 10.78 | 0.3 | air | asphere |
| 7 | 20.7085 | 1.4 | 1.84666 / 23.78 | element 4 |
| 8 | -23.7899 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 13.22 | 3.9944 | 1.6935 / 53.21 | element 5, asphere |
| 11 | -7.4732 | 0.15 | air |  |
| 12 | 10.1483 | 2.3583 | 1.58913 / 61.14 | element 6, asphere |
| 13 | -153.7008 | 0.7 | 1.84666 / 23.78 | element 7 |
| 14 | 4.5673 | d14 | air |  |
| 15 | 9.2793 | 2 | 1.48749 / 70.23 | element 8 |
| 16 | -19.5419 | 1.97979 | air |  |
| 17 | 88.5519 | 1.1 | 1.68893 / 31.07 | element 9 |
| 18 | infinity | 0.1 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.6 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 21 | infinity | 1 | air |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 7.5265E-04 | -6.9661E-06 | 5.7692E-08 |
| 3 | 0 | -3.4162E-04 | 9.098E-07 | 1.702E-08 |
| 5 | 0 | 1.3095E-03 | 7.7957E-06 | -2.9497E-07 |
| 6 | 0 | 4.2459E-04 | 3.343E-05 | -8.8443E-07 |
| 10 | 0 | -1.3437E-03 | -2.0825E-05 | 4.7918E-07 |
| 12 | 0 | 5.195E-04 | 2.8718E-05 | 8.6755E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.0308 | mm | 0.0161 | printed | lens table of Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 6.44337 | mm | 0.0258 | printed | lens table of Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 10.75208 | mm | 0.043 | printed | lens table of Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 5.0436 | mm | 0.0202 | printed | lens table of Embodiment 3 in text.md |
| f_5 | focal length | position 5 | 8.31583 | mm | 0.0333 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
