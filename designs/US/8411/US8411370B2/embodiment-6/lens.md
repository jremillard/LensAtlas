# Zoom lens, 13 elements, 4.78 to 85.6 mm, f/3.3 to 5.74

- lens: US8411370B2/embodiment-6
- source: US8411370B2
- example: Embodiment 6, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.78 to 85.6
- f_number: 3.3 to 5.74
- half_field_deg: 40.55 to 2.56
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging apparatus". It has 13
elements and 6 aspheric surfaces. The focal length is 4.78 to 85.6 mm at f/3.3 to 5.74, with a half
field of 40.55 to 2.56 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d20 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.78 | 3.3 | 40.55 | 0.35 | 18.23 | 7.2 | 4.208 | 4.184 |
| 2 | 16.01 | 4.17 | 13.41 | 13.533 | 7.03 | 3.085 | 11.315 | 7.75 |
| 3 | 85.6 | 5.74 | 2.56 | 26.958 | 0.45 | 0.7 | 23.895 | 4.997 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 55.361 | 0.9 | 1.84666 / 23.78 | element 1 |
| 2 | 31.874 | 4.62 | 1.497 / 81.608 | element 2 |
| 3 | -153.898 | 0.15 | air |  |
| 4 | 26.765 | 2.785 | 1.72916 / 54.674 | element 3 |
| 5 | 63.037 | d5 | air |  |
| 6 | 128.554 | 0.3 | 1.80139 / 45.45 | element 4, asphere |
| 7 | 6.49 | 2.916 | air | asphere |
| 8 | -17.5 | 0.45 | 1.755 / 52.323 | element 5 |
| 9 | 9.096 | 0.25 | air |  |
| 10 | 7 | 1.841 | 1.92286 / 20.88 | element 6, asphere |
| 11 | 21.077 | d11 | air | asphere |
| 12 | infinity | 0 | air | stop in the patent, stop |
| 13 | 6.398 | 1.461 | 1.497 / 81.608 | element 7 |
| 14 | -62.405 | 1.65 | air |  |
| 15 | 12.951 | 1.2 | 1.76802 / 49.241 | element 8, asphere |
| 16 | -42.137 | 0.4 | 1.8061 / 33.269 | element 9 |
| 17 | 8 | d17 | air |  |
| 18 | 24.656 | 1.35 | 1.618 / 63.39 | element 10 |
| 19 | -16.655 | 0.35 | 1.68893 / 31.161 | element 11 |
| 20 | -41.958 | d20 | air |  |
| 21 | 14.66 | 1.627 | 1.7433 / 49.326 | element 12, asphere |
| 22 | -160 | 0.4 | 1.84666 / 23.78 | element 13 |
| 23 | 42.012 | d23 | air |  |
| 24 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 25 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 2.94783E-04 | -9.6013E-08 | -1.47436E-07 | 1.56181E-09 |
| 7 | 0 | -2.68801E-04 | 1.71359E-05 | 1.13507E-07 | -7.16649E-09 |
| 10 | -2.57276 | -4.2716E-04 | 2.41367E-05 | -6.2857E-07 | 0 |
| 11 | 0 | -7.03057E-04 | 2.24884E-05 | -1.06302E-06 | 1.13224E-08 |
| 15 | 0 | -5.94875E-04 | -9.46913E-06 | -7.72064E-07 | 0 |
| 21 | 0 | -3.19776E-05 | 1.58179E-06 | -3.70953E-08 | 4.94926E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.78 | mm | 0.0191 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 16.01 | mm | 0.064 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 85.6 | mm | 0.342 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
