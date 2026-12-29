# Zoom lens, 11 elements, 16.73 to 26.68 mm, f/2.2 to 2.61

- lens: US7489449B2/table-13
- source: US7489449B2
- example: Table 13, TABLE-US-00013 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.73 to 26.68
- f_number: 2.2 to 2.61
- half_field_deg: 33.7 to 22.35
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Fujinon Corporation from the patent "Zoom lens for projection and projection display
device". It has 11 elements and 2 aspheric surfaces. The focal length is 16.73 to 26.68 mm at f/2.2
to 2.61, with a half field of 33.7 to 22.35 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d11 | d13 | d21 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 16.73 | 2.2 | 33.7 | 22.93 | 17.32 | 0.71 | 34.8 | 0.517919 |
| 2 | 21.14 | 2.4 | 27.65 | 13.24 | 16.54 | 2.46 | 39.58 | 0.427974 |
| 3 | 26.68 | 2.61 | 22.35 | 6.43 | 13.29 | 4.98 | 44.62 | 0.289286 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 64.818 | 4.97 | 1.62041 / 60.3 | element 1 |
| 2 | 240.522 | 0.5 | air |  |
| 3 | 42.703 | 1.8 | 1.83481 / 42.7 | element 2 |
| 4 | 21.051 | 5.5 | air |  |
| 5 | 98.722 | 1.6 | 1.83481 / 42.7 | element 3 |
| 6 | 24.578 | 3.76 | air |  |
| 7 | 176.551 | 4.13 | 1.84666 / 23.8 | element 4 |
| 8 | -55.759 | 1.5 | 1.62041 / 60.3 | element 5 |
| 9 | 42.887 | d9 | air |  |
| 10 | 31.362 | 5.46 | 1.54814 / 45.8 | element 6 |
| 11 | -115.417 | d11 | air |  |
| 12 | 23.819 | 4.62 | 1.48749 / 70.4 | element 7 |
| 13 | -58.841 | d13 | air |  |
| 14 | 180.55 | 1.2 | 1.68893 / 31.1 | element 8, asphere |
| 15 | 21.503 | 3.69 | air | asphere |
| 16 | -17.877 | 1.2 | 1.84666 / 23.8 | element 9 |
| 17 | 161.703 | 0.2 | air |  |
| 18 | 483.023 | 3.94 | 1.72916 / 54.7 | element 10 |
| 19 | -22.008 | 0.2 | air |  |
| 20 | 256.392 | 4.63 | 1.6727 / 32.2 | element 11 |
| 21 | -21.801 | d21 | air |  |
| 22 | infinity | 1.05 | 1.50847 / 61.2 |  |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 14 | -1 | -4.4478601E-05 | -9.7193332E-05 | -2.6444047E-06 | 3.2732874E-07 | 3.6625704E-08 | 6.0488636E-10 | -2.9767725E-10 |
| 15 | -1 | -2.1031638E-05 | -6.4551011E-05 | 1.6273821E-06 | 2.2105015E-07 | 9.9824025E-10 | -1.1922713E-09 | -1.2686129E-10 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 14 | -4.9838346E-11 | -4.2017525E-12 | -3.8320057E-14 | 5.6929325E-14 | 1.0543505E-14 | 8.3823551E-16 | -1.7488501E-16 |
| 15 | 4.3099126E-12 | -6.0208214E-13 | 1.9563944E-13 | 1.1290245E-14 | -2.985645E-15 | -1.1153269E-15 | 1.406152E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.73 | mm | 0.0669 | printed | TABLE-US-00013 or the text next to it |
| f_2 | focal length | position 2 | 21.14 | mm | 0.0846 | printed | TABLE-US-00013 or the text next to it |
| f_3 | focal length | position 3 | 26.68 | mm | 0.107 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
