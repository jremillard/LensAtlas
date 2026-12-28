# Zoom lens, 12 elements, 20.603 to 38.803 mm, f/2.91

- lens: US12248127B2/embodiment-5
- source: US12248127B2
- example: Embodiment 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 20.603 to 38.803
- f_number: 2.91
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Zoom lens and image device". It has 12 elements and
5 aspheric surfaces. The focal length is 20.603 to 38.803 mm at f/2.91. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 11 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d10 | d16 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 20.603 | 2.91 | not given | 12.353 | 12.197 | 2.959 | 6.456 | 13.001 |
| 2 | 28.305 | 2.91 | not given | 6.131 | 6.641 | 2.195 | 7.219 | 20.882 |
| 3 | 38.803 | 2.91 | not given | 1.113 | 1.5 | 3.438 | 5.977 | 27.959 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.431 | 1.5 | 1.72916 / 54.67 | element 1 |
| 2 | 18.851 | 8.3 | air |  |
| 3 | 206.724 | 1.2 | 1.497 / 81.61 | element 2 |
| 4 | 23.053 | 4.75 | air |  |
| 5 | 63.842 | 3.6 | 1.58144 / 40.75 | element 3, asphere |
| 6 | 473.989 | d6 | air |  |
| 7 | 44.365 | 2.6 | 1.85025 / 30.05 | element 4 |
| 8 | 205.807 | 2.3 | air |  |
| 9 | -26.627 | 1 | 1.6516 / 58.55 | element 5 |
| 10 | -57.608 | d10 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 30.005 | 5.5 | 1.4971 / 81.56 | element 6, asphere |
| 13 | -42.901 | 0.2 | air | asphere |
| 14 | 67.771 | 1 | 1.69895 / 30.05 | element 7 |
| 15 | 21.567 | 8.3 | 1.497 / 81.61 | element 8 |
| 16 | -28.302 | d16 | air |  |
| 17 | -225.29 | 0.8 | 1.48749 / 70.44 | element 9 |
| 18 | 20.336 | d18 | air |  |
| 19 | 28.053 | 9 | 1.497 / 81.61 | element 10 |
| 20 | -25.778 | 0.36 | air |  |
| 21 | -199.876 | 1 | 1.48749 / 70.44 | element 11 |
| 22 | 36.384 | 5.6 | air |  |
| 23 | -46.528 | 1.5 | 1.6935 / 53.2 | element 12, asphere |
| 24 | -322.828 | d24 | air | asphere |
| 25 | infinity | 2.5 | 1.5168 / 64.17 |  |
| 26 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 5 | 0 | 1.50123E-05 | 1.01378E-08 | 1.54171E-10 | -5.82881E-13 | 1.29706E-15 |
| 12 | 0 | -1.35562E-05 | 1.42835E-08 | 2.01889E-10 | -8.41463E-13 | 5.67008E-15 |
| 13 | 0 | 2.03313E-05 | 2.56042E-08 | 7.97875E-12 | 6.50224E-13 | 2.72603E-15 |
| 23 | 0 | -1.0439E-04 | 3.52369E-07 | 8.34182E-12 | -5.6518E-12 | 4.03488E-15 |
| 24 | 0 | -7.41185E-05 | 4.30076E-07 | -4.27344E-10 | -3.46987E-12 | 8.46178E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 20.603 | mm | 0.0824 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 28.305 | mm | 0.113 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 38.803 | mm | 0.155 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 21.633 mm at position 1: no field angle is given for it.
- Image height 21.633 mm at position 2: no field angle is given for it.
- Image height 21.633 mm at position 3: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
