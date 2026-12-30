# Zoom lens, 7 elements, 6.24 to 17.77 mm, f/1.96 to 3.8

- lens: US7626768B2/embodiment-20
- source: US7626768B2
- example: Embodiment 20, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.24 to 17.77
- f_number: 1.96 to 3.8
- half_field_deg: 36.91 to 14.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Casio Computer Co., Ltd. from the patent "Zoom lens and camera with zoom lens". It
has 7 elements and 6 aspheric surfaces. The focal length is 6.24 to 17.77 mm at f/1.96 to 3.8, with
a half field of 36.91 to 14.48 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 6.24 | 1.96 | 36.905 | 10.82 | 6.48 | 0.76 | 0.470754 |
| 2 | 10.53 | 2.65 | 23.545 | 4.83 | 7.63 | 3.33 | 0.475173 |
| 3 | 17.77 | 3.8 | 14.485 | 1.15 | 10.44 | 6.5 | 0.465785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.937 | 0.72 | 1.8208 / 42.71 | element 1, asphere |
| 2 | 5.803 | 3.4 | air | asphere |
| 3 | 11.046 | 1.6 | 1.84666 / 23.78 | element 2 |
| 4 | 50.714 | 1.19 | air |  |
| 5 | -10.906 | 0.6 | 1.72916 / 54.66 | element 3 |
| 6 | 217.04 | d6 | air |  |
| 7 | 6.498 | 2.29 | 1.694 / 56.3 | element 4, asphere |
| 8 | -19.146 | 0.1 | air | asphere |
| 9 | 9.474 | 0.7 | 1.94595 / 17.98 | element 5 |
| 10 | 5.53 | 2.59 | air |  |
| 11 | -17.031 | 1.15 | 1.48749 / 70.45 | element 6 |
| 12 | -7.278 | d12 | air |  |
| 13 | -33.208 | 1.2 | 1.5247 / 56.24 | element 7, asphere |
| 14 | 96.11 | d14 | air | asphere |
| 15 | infinity | 0.64 | 1.54892 / 69.76 |  |
| 16 | infinity | 0.64 | air |  |
| 17 | infinity | 0.64 | 1.5168 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 6.04773E-04 | -3.93535E-05 | 1.50574E-06 | -2.68733E-08 | 1.91711E-10 |
| 2 | 0 | 2.82447E-04 | -3.82997E-05 | -1.81821E-07 | 6.33095E-08 | -1.66775E-09 |
| 7 | 0 | -4.84216E-04 | -3.64447E-06 | 1.18953E-07 | -7.5055E-10 | 0 |
| 8 | 0 | 5.48392E-04 | -7.15368E-06 | 4.10325E-07 | -4.5899E-09 | 0 |
| 13 | 0 | -3.60325E-03 | -1.5052E-04 | 1.46674E-05 | -1.54888E-07 | -4.61722E-08 |
| 14 | 0 | -3.61113E-03 | -5.28512E-05 | 9.98329E-06 | -4.42543E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.24 | mm | 0.025 | printed | lens table of Embodiment 20 in text.md |
| f_2 | focal length | position 2 | 10.53 | mm | 0.0421 | printed | lens table of Embodiment 20 in text.md |
| f_3 | focal length | position 3 | 17.77 | mm | 0.0711 | printed | lens table of Embodiment 20 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent only says that the fourth lens element is "disposed right behind an aperture
  stop". It prints no distance, so the stop is put at surface 7, the front of that element.
