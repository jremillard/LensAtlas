# Zoom lens, 21 elements, 19 to 90 mm, f/4

- lens: US12529866B2/embodiment-4
- source: US12529866B2
- example: Embodiment 4, in text.md
- type: zoom lens
- elements: 21
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 19 to 90
- f_number: 4
- half_field_deg: 39.3 to 9.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Lens apparatus, imaging apparatus, imaging
system, processing apparatus, and storage medium". It has 21 elements and 3 aspheric surfaces. The
focal length is 19 to 90 mm at f/4, with a half field of 39.3 to 9.8 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1.945 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d15 | d22 | d23 | d25 | d30 |
|---|---|---|---|---|---|---|---|---|
| 1 | 19 | 4 | 39.3 | 0.96 | 30.43 | 9.15 | 24.43 | 1.76 |
| 2 | 37.88 | 4 | 22.32 | 19.15 | 12.24 | 11.95 | 13.27 | 10.13 |
| 3 | 90 | 4 | 9.8 | 29.68 | 1.7 | 1.71 | 2.02 | 31.6 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 104.521 | 2.7 | 1.7725 / 49.6 | element 1, asphere |
| 2 | 30.315 | 14.58 | air |  |
| 3 | -63.571 | 1.98 | 1.7725 / 49.6 | element 2 |
| 4 | 199.025 | 3.89 | air |  |
| 5 | 74.494 | 3.29 | 1.89286 / 20.4 | element 3 |
| 6 | 115.023 | 2.02 | air |  |
| 7 | 116.955 | 7.83 | 1.62041 / 60.3 | element 4 |
| 8 | -78.664 | 0.2 | air |  |
| 9 | 81.511 | 1.89 | 1.85478 / 24.8 | element 5 |
| 10 | 36.329 | 6.64 | 1.497 / 81.5 | element 6 |
| 11 | 331.011 | 3.24 | air |  |
| 12 | 115.367 | 4.63 | 1.59522 / 67.7 | element 7 |
| 13 | -164.145 | 0.18 | air |  |
| 14 | 63.769 | 4.6 | 1.76385 / 48.5 | element 8 |
| 15 | 875.792 | d15 | air |  |
| 16 | 184.662 | 1.26 | 1.883 / 40.8 | element 9, asphere |
| 17 | 25.638 | 3.57 | air |  |
| 18 | -158.203 | 1.08 | 1.59522 / 67.7 | element 10 |
| 19 | 28.243 | 3.98 | 1.85478 / 24.8 | element 11 |
| 20 | -926.47 | 3 | air |  |
| 21 | -40.093 | 1.08 | 1.76385 / 48.5 | element 12 |
| 22 | -458.726 | d22 | air |  |
| 23 | infinity | d23 | air | stop |
| 24 | 37.25 | 4.66 | 1.59522 / 67.7 | element 13 |
| 25 | 133.331 | d25 | air | asphere |
| 26 | 118.893 | 5.48 | 1.497 / 81.5 | element 14 |
| 27 | -53.6 | 0.18 | air |  |
| 28 | 40.924 | 1.49 | 2.001 / 29.1 | element 15 |
| 29 | 26.603 | 4.13 | 1.497 / 81.5 | element 16 |
| 30 | 116.235 | d30 | air |  |
| 31 | 40.142 | 2.87 | 1.95906 / 17.5 | element 17 |
| 32 | 95.191 | 1.49 | 2.00069 / 25.5 | element 18 |
| 33 | 33.561 | 4.2 | air |  |
| 34 | -770.312 | 3.44 | 1.48749 / 70.2 | element 19 |
| 35 | -41.561 | 0.18 | air |  |
| 36 | 395.833 | 6.22 | 1.497 / 81.5 | element 20 |
| 37 | -24.801 | 1.68 | 1.95375 / 32.3 | element 21 |
| 38 | -124.306 | 45.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 6.63182 | 8.41422E-08 | 4.0532E-11 | -6.76543E-13 |
| 16 | 0 | 2.77839E-07 | -1.12528E-09 | -1.24698E-12 |
| 25 | 0 | 6.24439E-06 | 6.92935E-10 | 1.01985E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 19 | mm | 0.076 | printed | lens table of Embodiment 4 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 45.29 | mm | 0.181 | printed | lens table of Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 37.88 | mm | 0.152 | printed | lens table of Embodiment 4 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 45.29 | mm | 0.181 | printed | lens table of Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 90 | mm | 0.36 | printed | lens table of Embodiment 4 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 45.29 | mm | 0.181 | printed | lens table of Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
