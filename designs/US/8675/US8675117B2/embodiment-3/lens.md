# Zoom lens, 10 elements, 4.38 to 51.5 mm, f/3.37 to 5.84

- lens: US8675117B2/embodiment-3
- source: US8675117B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.38 to 51.5
- f_number: 3.37 to 5.84
- half_field_deg: 41.48 to 4.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Imaging unit for wide-angle and telephoto zooming
and imaging apparatus incorporating the same". It has 10 elements and 7 aspheric surfaces. The focal
length is 4.38 to 51.5 mm at f/3.37 to 5.84, with a half field of 41.48 to 4.3 degrees. The table
gives 3 positions.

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
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d19 |
|---|---|---|---|---|---|---|
| 1 | 4.38 | 3.37 | 41.48 | 0.35 | 12.533 | 8.227 |
| 2 | 14.79 | 5.05 | 14.68 | 11.326 | 4.522 | 13.816 |
| 3 | 51.5 | 5.84 | 4.3 | 23.711 | 0.2 | 16.232 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 61.91 | 0.6 | 1.84666 / 23.78 | element 1 |
| 2 | 30.76 | 2.692 | 1.59282 / 68.624 | element 2 |
| 3 | -168.93 | 0.15 | air |  |
| 4 | 26 | 1.889 | 1.7725 / 49.624 | element 3 |
| 5 | 58.03 | d5 | air |  |
| 6 | 18 | 0.5 | 1.8802 / 37.22 | element 4, asphere |
| 7 | 4.59 | 2.599 | air | asphere |
| 8 | -24.61 | 0.4 | 1.7725 / 49.624 | element 5 |
| 9 | 10.24 | 0.35 | air |  |
| 10 | 10 | 1.297 | 2.0017 / 19.324 | element 6 |
| 11 | 43.38 | d11 | air | asphere |
| 12 | infinity | 0.1 | air | stop in the patent, stop |
| 13 | 4.2 | 1.6 | 1.58913 / 61.251 | element 7, asphere |
| 14 | -80 | 0.206 | air | asphere |
| 15 | 47.81 | 1.5 | 1.497 / 81.608 | element 8 |
| 16 | -12.34 | 0.6 | 1.74077 / 27.761 | element 9 |
| 17 | 8.6 | 0.3 | air |  |
| 18 | 9.31 | 0.817 | 1.61881 / 63.855 | element 10, asphere |
| 19 | 55.19 | d19 | air | asphere |
| 20 | infinity | 0.1 | 1.5168 / 64.2 |  |
| 21 | infinity | 0.1 | air |  |
| 22 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 23 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 4.08242 | -2.71576E-04 | -3.42741E-06 | -1.57971E-07 | 3.09566E-09 |
| 7 | -0.338986 | 3.88422E-04 | 4.62718E-05 | 5.80287E-07 | -9.3021E-08 |
| 11 | -238.67 | 7.38773E-05 | -1.98687E-05 | 1.06844E-06 | -2.42865E-08 |
| 13 | 0 | -9.21344E-04 | -2.68616E-04 | 5.28875E-05 | -1.22228E-05 |
| 14 | 0 | -1.68597E-03 | -1.39654E-04 | -2.85308E-05 | -3.38493E-06 |
| 18 | -20.8653 | -3.12947E-03 | -3.31468E-04 | -3.96799E-04 | 3.76249E-05 |
| 19 | -2023.91 | -1.19303E-06 | -3.70664E-04 | -1.45787E-04 | 1.12636E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.38 | mm | 0.0175 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 14.79 | mm | 0.0592 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 51.5 | mm | 0.206 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
