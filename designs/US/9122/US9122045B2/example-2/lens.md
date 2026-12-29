# Zoom lens, 15 elements, 1 to 1.7 mm, f/1.6

- lens: US9122045B2/example-2
- source: US9122045B2
- example: Example 2, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 1.7
- f_number: 1.6
- half_field_deg: 25.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM CORPORATION from the patent "Projection zoom lens and projection type
display device". It has 15 elements and 2 aspheric surfaces. The focal length is 1 to 1.7 mm at
f/1.6, with a half field of 25.7 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 | d25 | d29 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.6 | 25.7 | 1.038 | 1.142 | 0.147 | 0.193 | 0.018 | -0.006136 |
| 2 | 1.37 | 1.71 | 19.3 | 0.427 | 0.906 | 0.153 | 0.713 | 0.337 | -0.008736 |
| 3 | 1.7 | 2 | 15.7 | 0.167 | 0.395 | 0.353 | 1.096 | 0.522 | -0.010216 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.891 | 0.176 | 1.491 / 57.58 | element 1, asphere |
| 2 | -2.749 | 0.053 | air | asphere |
| 3 | 2.288 | 0.073 | 1.6204 / 60.29 | element 2 |
| 4 | 1.162 | 0.536 | air |  |
| 5 | -1.959 | 0.066 | 1.5163 / 64.14 | element 3 |
| 6 | 3.856 | d6 | air |  |
| 7 | 4.49 | 0.223 | 1.8 / 29.84 | element 4 |
| 8 | -7.906 | 0.007 | air |  |
| 9 | 3.298 | 0.357 | 1.834 / 37.16 | element 5 |
| 10 | -2.681 | 0.062 | 1.8467 / 23.78 | element 6 |
| 11 | 32.701 | d11 | air |  |
| 12 | -2.414 | 0.057 | 1.5955 / 39.24 | element 7 |
| 13 | 2.058 | 0.312 | 1.6779 / 55.34 | element 8 |
| 14 | -2.572 | d14 | air |  |
| 15 | 2.047 | 0.151 | 1.7234 / 37.95 | element 9 |
| 16 | 12.135 | d16 | air |  |
| 17 | -2.621 | 0.111 | 1.7174 / 29.52 | element 10 |
| 18 | 1.377 | 0.146 | air |  |
| 19 | -57.873 | 0.129 | 1.7725 / 49.6 | element 11 |
| 20 | -1.959 | 0.063 | air |  |
| 21 | -0.982 | 0.107 | 1.6668 / 33.05 | element 12 |
| 22 | 1.587 | 0.34 | 1.6516 / 58.55 | element 13 |
| 23 | -1.591 | 0.204 | air |  |
| 24 | 7.563 | 0.188 | 1.801 / 34.97 | element 14 |
| 25 | -3.281 | d25 | air |  |
| 26 | 3.098 | 0.235 | 1.6204 / 60.29 | element 15 |
| 27 | -3.914 | 0.638 | air |  |
| 28 | infinity | 1.034 | 1.5163 / 64.14 |  |
| 29 | infinity | d29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.63029 | 8.551E-02 | 5.133E-01 | -1.45894E+00 | 1.97503E+00 | -1.77169E+00 | 2.13722E+00 | -4.06832E+00 |
| 2 | -77.785 | -4.1274E-01 | 6.3155E-01 | 1.37253E+00 | -4.66014E+00 | 3.84963E+00 | 2.4626E+00 | -6.25998E+00 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | 5.37041E+00 | -3.47115E+00 | 3.4179E-01 | 8.3814E-01 | -4.3616E-01 | 6.576E-02 |
| 2 | 2.85853E+00 | 1.8605E-01 | 2.57237E+00 | -5.13418E+00 | 3.28205E+00 | -7.3421E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 1.37 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 1.7 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  conic constants.
- Field: the plots of the patent are labelled up to these angles.
- Aperture: the plots of the patent are labelled with these F-numbers.
