# Zoom lens, 6 elements, 4.37 to 20.57 mm, f/2.46 to 6.08

- lens: US7978420B2/embodiment-1
- source: US7978420B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.37 to 20.57
- f_number: 2.46 to 6.08
- half_field_deg: 42.88 to 10.42
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 6 elements
and 8 aspheric surfaces. The focal length is 4.37 to 20.57 mm at f/2.46 to 6.08, with a half field
of 42.88 to 10.42 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d10 | d12 | d17 |
|---|---|---|---|---|---|---|---|
| 1 | 4.37 | 2.46 | 42.88 | 15.096 | 4.441 | 1.966 | 0.02638 |
| 2 | 9.51 | 3.63 | 22.03 | 5.305 | 10.273 | 1.599 | 0.023348 |
| 3 | 20.57 | 6.08 | 10.42 | 0.547 | 21.729 | 1.636 | 0.026774 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 0.8 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 5.108 | 1.739 | air | asphere |
| 3 | 8.5376 | 1.862 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 15.0429 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.929 | 1.7 | 1.62263 / 58.16 | element 3, asphere |
| 7 | -27.333 | 0.1 | air | asphere |
| 8 | 17.071 | 1.6 | 1.83481 / 42.72 | element 4 |
| 9 | -5.187 | 0.4 | 1.68893 / 31.16 | element 5 |
| 10 | 4.413 | d10 | air | asphere |
| 11 | 24.193 | 1.55 | 1.76802 / 49.24 | element 6, asphere |
| 12 | -26.664 | d12 | air |  |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.72 | air |  |
| 15 | infinity | 0.5 | 1.56883 / 56.04 |  |
| 16 | infinity | 0.6 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 6.4587 | -5.1726E-05 | 4.666E-06 | -1.5055E-07 | 1.1104E-09 |
| 2 | -0.528 | -6.705E-04 | 5.7858E-05 | -1.6307E-06 | 6.9904E-09 |
| 3 | 0.3722 | -1.0103E-03 | 4.7777E-05 | -1.747E-06 | 2.2124E-08 |
| 4 | -4.5358 | -6.1371E-04 | 3.4761E-05 | -1.5027E-06 | 2.2902E-08 |
| 6 | 0.34259 | -1.4084E-03 | -1.0807E-04 | -1.3862E-06 | -1.2258E-06 |
| 7 | 28.708 | -4.3244E-04 | -1.9578E-05 | -6.6201E-06 | -4.426E-07 |
| 10 | 0.86262 | 1.4897E-03 | 5.393E-05 | 0 | 0 |
| 11 | 0 | -3.2626E-04 | 2.3407E-05 | -9.2323E-07 | 1.3987E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.37 | mm | 0.0175 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 9.51 | mm | 0.038 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 20.57 | mm | 0.0823 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
