# Zoom lens, 14 elements, 22.7 to 67.9 mm, f/2.92

- lens: US11079577B2/example-5
- source: US11079577B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 22.7 to 67.9
- f_number: 2.92
- half_field_deg: 45.62 to 16.89
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by NIKON CORPORATION from the patent "Variable magnification optical system, optical
apparatus, and method for producing variable magnification optical system". It has 14 elements and 3
aspheric surfaces. The focal length is 22.7 to 67.9 mm at f/2.92, with a half field of 45.62 to
16.89 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 22.7 | 2.92 | 45.62 | 63.857 | 2.202 | 19.524 | 8.007 | 5.193 | 16.188781 |
| 2 | 50 | 2.92 | 22.96 | 10.035 | 10.972 | 10.852 | 19.445 | 10.974 | 19.692758 |
| 3 | 67.9 | 2.92 | 16.89 | 2.501 | 22.702 | 10.688 | 19.346 | 6.787 | 24.206947 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 217.2239 | 2.9 | 1.74389 / 49.53 | element 1 |
| 2 | 30.2414 | 13.112 | air | asphere |
| 3 | 1223.5572 | 2.1 | 1.59349 / 67 | element 2 |
| 4 | 35.8181 | 6.436 | 2.00069 / 25.46 | element 3 |
| 5 | 72.5839 | d5 | air |  |
| 6 | 128.9112 | 7.447 | 1.816 / 46.59 | element 4 |
| 7 | -39.6982 | 1.5 | 1.85 / 27.03 | element 5 |
| 8 | -142.9408 | 1 | air |  |
| 9 | 40.8283 | 1.5 | 1.80518 / 25.45 | element 6 |
| 10 | 25.0719 | 10.948 | 1.603 / 65.44 | element 7 |
| 11 | -92.3055 | d11 | air |  |
| 12 | infinity | 2.486 | air | stop |
| 13 | -55.5201 | 1.3 | 1.90265 / 35.72 | element 8 |
| 14 | 121.6217 | 1.19 | air |  |
| 15 | -124.4061 | 1.3 | 1.6727 / 32.18 | element 9 |
| 16 | 22.4038 | 6.4 | 1.80809 / 22.74 | element 10 |
| 17 | -97.2368 | d17 | air |  |
| 18 | 62.1388 | 6.9 | 1.48749 / 70.32 | element 11 |
| 19 | -23.2151 | 1.3 | 1.78472 / 25.64 | element 12 |
| 20 | -50.9732 | d20 | air |  |
| 21 | 186.2633 | 4.2 | 1.58913 / 61.15 | element 13 |
| 22 | -79.5614 | d22 | air | asphere |
| 23 | -33.8149 | 1.5 | 1.58913 / 61.15 | element 14, asphere |
| 24 | -131.2649 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | -1 | 3.46899E-06 | 3.81982E-09 | -6.40834E-12 | 1.09738E-14 | -4.8216E-18 |
| 22 | 0 | 6.88818E-06 | -6.09818E-10 | 8.4466E-12 | -2.63571E-14 | 0 |
| 23 | 0 | 8.06346E-06 | -8.60497E-09 | 2.28581E-11 | -5.12367E-14 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 22.7 | mm | 0.0908 | printed | TABLE-US-00005 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 16.19 | mm | 0.0648 | printed | TABLE-US-00005 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 45.62 deg, position 1 | 19.34 | mm | 0.387 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | TABLE-US-00005 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 19.69 | mm | 0.0788 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 67.9 | mm | 0.272 | printed | TABLE-US-00005 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 24.21 | mm | 0.0968 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
