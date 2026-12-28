# Zoom lens, 13 elements, 16.48 to 77.6 mm, f/3.6 to 4.7

- lens: US9019618B2/embodiment-1
- source: US9019618B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 16.48 to 77.6
- f_number: 3.6 to 4.7
- half_field_deg: 21.01 to 5.32
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Variable focal length lens system and image pickup
apparatus". It has 13 elements and 6 aspheric surfaces. The focal length is 16.48 to 77.6 mm at
f/3.6 to 4.7, with a half field of 21.01 to 5.32 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d12 | d18 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.48 | 3.596 | 21.012 | 0.8 | 3.7968 | 8.4905 | 4.0127 | 13.300285 |
| 2 | 28.978 | 3.9945 | 13.0385 | 8.4432 | 3.5566 | 4.8844 | 2.4642 | 21.623275 |
| 3 | 44.9999 | 4.3926 | 8.82645 | 13.8213 | 3.2104 | 2.8257 | 1.7129 | 29.578099 |
| 4 | 77.5997 | 4.6958 | 5.3245 | 21.4017 | 3.7968 | 0.6 | 1.2 | 38.402581 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.9872 | 1.5 | 1.92286 / 20.8 | element 1 |
| 2 | 39.2026 | 4.49 | 1.59282 / 68.63 | element 2 |
| 3 | 161.2682 | 0.1 | air |  |
| 4 | 37.1319 | 3.97 | 1.755 / 52.3 | element 3 |
| 5 | 147.9348 | d5 | air |  |
| 6 | 142.3818 | 1.4 | 1.834 / 37.36 | element 4, asphere |
| 7 | 11.5824 | 3.81 | air |  |
| 8 | -77.8738 | 0.9 | 1.7725 / 49.62 | element 5 |
| 9 | 10.3837 | 4.43 | 1.84666 / 23.83 | element 6 |
| 10 | -73.6708 | d10 | air |  |
| 11 | -16.2254 | 0.95 | 1.6968 / 55.34 | element 7, asphere |
| 12 | -212.0156 | d12 | air | asphere |
| 13 | infinity | 0.4 | air | stop |
| 14 | 20.4442 | 2.77 | 1.59282 / 68.63 | element 8 |
| 15 | -65.0686 | 0.2 | air |  |
| 16 | 17.8247 | 4.09 | 1.497 / 81.6 | element 9 |
| 17 | -17.9369 | 0.9 | 1.90366 / 31.13 | element 10 |
| 18 | 130.1516 | d18 | air |  |
| 19 | 22.2006 | 4 | 1.58913 / 61.25 | element 11, asphere |
| 20 | -33.0262 | 11.04 | air | asphere |
| 21 | -12.9151 | 1.4 | 1.91082 / 35.25 | element 12 |
| 22 | -50.972 | 0.18 | air | asphere |
| 23 | 42.6426 | 3.07 | 1.7552 / 27.53 | element 13 |
| 24 | -60.0014 | d24 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 10 | 1.29508E-05 | -3.2705E-08 | 2.3361E-10 | -7.97594E-13 |
| 11 | 0 | -2.57674E-05 | -1.71718E-07 | 2.88656E-09 | -5.45824E-11 |
| 12 | 0 | -3.39268E-05 | 0 | 0 | 0 |
| 19 | 0 | -6.80801E-05 | -1.89726E-07 | -1.33019E-09 | 1.73523E-12 |
| 20 | 0 | -1.22738E-05 | -3.3003E-07 | 0 | 0 |
| 22 | 0 | 7.09791E-05 | 1.96619E-07 | -1.02451E-09 | -1.10974E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.48 | mm | 0.0659 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 13.3 | mm | 0.0532 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 28.978 | mm | 0.116 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 21.6226 | mm | 0.0865 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 44.9999 | mm | 0.18 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 29.5775 | mm | 0.118 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 77.5997 | mm | 0.31 | printed | TABLE-US-00001 or the text next to it |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 38.4013 | mm | 0.154 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
