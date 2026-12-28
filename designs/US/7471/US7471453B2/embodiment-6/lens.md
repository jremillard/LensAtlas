# Zoom lens, 9 elements, 5.84 to 23.19 mm, f/2.87 to 3.83

- lens: US7471453B2/embodiment-6
- source: US7471453B2
- example: Embodiment 6, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.84 to 23.19
- f_number: 2.87 to 3.83
- half_field_deg: 33.45 to 9.17
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 4 aspheric surfaces. The focal length is 5.84 to 23.19 mm at f/2.87 to 3.83,
with a half field of 33.45 to 9.17 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.84 | 2.87 | 33.45 | 0.8 | 26.002 | 0.799 | 5.991 | 1.079841 |
| 2 | 11.6 | 3.29 | 18.01 | 9.959 | 12.58 | 5.097 | 5.952 | 1.078711 |
| 3 | 23.19 | 3.83 | 9.17 | 17.001 | 0.455 | 11.028 | 5.115 | 1.11599 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.145 | 1 | 1.84666 / 23.8 | element 1 |
| 2 | 19.462 | 9.241 | air |  |
| 3 | infinity | 20 | 1.84666 / 23.8 |  |
| 4 | infinity | 0.3 | air |  |
| 5 | 26.445 | 4.025 | 1.72 / 50.3 | element 2 |
| 6 | -195.628 | d6 | air |  |
| 7 | 44.928 | 1 | 1.8061 / 33.3 | element 3 |
| 8 | 8.149 | 4.685 | air |  |
| 9 | -30.882 | 0.8 | 1.66547 / 55.2 | element 4, asphere |
| 10 | 31.268 | 0.792 | air | asphere |
| 11 | 22.734 | 2.3 | 1.84666 / 23.8 | element 5 |
| 12 | -62.669 | d12 | air |  |
| 13 | infinity | 0.9 | air | stop |
| 14 | 17.19 | 4.003 | 1.72916 / 54.7 | element 6 |
| 15 | -51.573 | 1.619 | air |  |
| 16 | 7.269 | 2.498 | 1.66547 / 55.2 | element 7, asphere |
| 17 | -1747.278 | 0.7 | 1.84666 / 23.8 | element 8 |
| 18 | 5.832 | d18 | air |  |
| 19 | 7.982 | 2.15 | 1.8047 / 41 | element 9, asphere |
| 20 | 15.306 | d20 | air |  |
| 21 | infinity | 2.1 | 1.5168 / 64.2 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | 0 | -2.54E-04 | 1.08E-05 | -7.97E-08 | -3.59E-10 |
| 10 | 0 | -2.47E-04 | 1.11E-05 | -1.05E-07 | -2.62E-10 |
| 16 | 0 | 2.56E-05 | -1.53E-05 | 2.75E-06 | -1.65E-07 |
| 19 | 0 | -9.85E-05 | 1.04E-06 | -5.24E-08 | 5.15E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.84 | mm | 0.0234 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 11.6 | mm | 0.051 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 23.19 | mm | 0.0928 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  stop.
