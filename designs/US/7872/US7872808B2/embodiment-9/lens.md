# Zoom lens, 12 elements, 103 to 293 mm, f/4.6 to 5.6

- lens: US7872808B2/embodiment-9
- source: US7872808B2
- example: Numerical Embodiment 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 293
- f_number: 4.6 to 5.6
- half_field_deg: 11.86 to 4.22
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens system and camera including the
same". It has 12 elements and one aspheric surface. The focal length is 103 to 293 mm at f/4.6 to
5.6, with a half field of 11.86 to 4.22 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d9 | d14 | d17 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | 4.6 | 11.86 | 3.65 | 28.64 | 3.03 | 30.5 | 38.783864 |
| 2 | 165.01 | 4.84 | 7.47 | 31.26 | 11.37 | 19.35 | 22 | 43.829857 |
| 3 | 293 | 5.6 | 4.22 | 65.2 | 0.98 | 27.27 | 0.99 | 55.981932 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 146.781 | 2.7 | 1.80518 / 25.4 | element 1 |
| 2 | 93.718 | 7.2 | 1.497 / 81.5 | element 2 |
| 3 | -249.902 | 0.2 | air |  |
| 4 | 63.35 | 4.4 | 1.48749 / 70.2 | element 3 |
| 5 | 120.233 | d5 | air |  |
| 6 | -58.541 | 1.4 | 1.8352 / 53 | element 4 |
| 7 | 121.302 | 2.06 | air | asphere |
| 8 | 122.463 | 3.6 | 2.14352 / 17.8 | element 5 |
| 9 | 448.95 | d9 | air |  |
| 10 | infinity | 3.52 | air | stop |
| 11 | -457.626 | 1.6 | 1.84666 / 23.8 | element 6 |
| 12 | 104.693 | 2.6 | air |  |
| 13 | 99.072 | 5.3 | 1.6223 / 53.2 | element 7 |
| 14 | -46.168 | d14 | air |  |
| 15 | 39.901 | 6.5 | 1.48749 / 70.2 | element 8 |
| 16 | -40.538 | 1.4 | 1.834 / 37.2 | element 9 |
| 17 | -99.552 | d17 | air |  |
| 18 | -147.331 | 1.1 | 1.83481 / 42.7 | element 10 |
| 19 | 44.645 | 1.15 | air |  |
| 20 | -730.875 | 1.1 | 1.83481 / 42.7 | element 11 |
| 21 | 22.881 | 2.9 | 1.76182 / 26.5 | element 12 |
| 22 | -831.9 | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -6.71946 | 5.52592E-07 | 6.3071E-10 | -2.89235E-12 | 2.9981E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 165.01 | mm | 0.66 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 293 | mm | 1.17 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, conic
  constants.
