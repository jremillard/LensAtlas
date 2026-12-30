# Zoom lens, 7 elements, 5.04 to 19.26 mm, f/2.82 to 6.03

- lens: US7940474B2/embodiment-2
- source: US7940474B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.04 to 19.26
- f_number: 2.82 to 6.03
- half_field_deg: 39.2 to 11.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 7 elements
and 3 aspheric surfaces. The focal length is 5.04 to 19.26 mm at f/2.82 to 6.03, with a half field
of 39.2 to 11.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 5 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d12 | d14 | d18 |
|---|---|---|---|---|---|---|---|
| 1 | 5.04 | 2.82 | 39.2 | 14.48 | 4.52 | 3.22 | 0.399283 |
| 2 | 10 | 3.98 | 21.65 | 5.67 | 10.7 | 2.51 | 0.387238 |
| 3 | 19.26 | 6.03 | 11.5 | 0.98 | 20.42 | 2.81 | 0.332457 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.088 | 1.1 | 1.858 / 40.1 | element 1, asphere |
| 2 | 4.286 | 2.03 | air | asphere |
| 3 | 8.416 | 1.67 | 1.92286 / 20.9 | element 2 |
| 4 | 17.647 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 5.566 | 1.38 | 1.766 / 46.8 | element 3, asphere |
| 7 | 58.838 | 0.35 | air |  |
| 8 | 6.236 | 1.19 | 1.51742 / 52.2 | element 4 |
| 9 | 34.448 | 0.45 | 1.92286 / 20.9 | element 5 |
| 10 | 4.092 | 0.52 | air |  |
| 11 | 71.173 | 1.12 | 1.80518 / 25.5 | element 6 |
| 12 | -13.958 | d12 | air |  |
| 13 | 18.321 | 1.57 | 1.51678 / 64.2 | element 7 |
| 14 | -43.056 | d14 | air |  |
| 15 | infinity | 0.3 | 1.51678 / 64.2 |  |
| 16 | infinity | 0.3 | air |  |
| 17 | infinity | 0.5 | 1.51678 / 64.2 |  |
| 18 | infinity | d18 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -4.6668E-04 | 1.41568E-05 | -2.15957E-07 | 1.34781E-09 |
| 2 | -0.462184 | -7.88756E-04 | -1.55754E-05 | 1.12464E-06 | -4.19529E-08 |
| 6 | -1 | 3.0449E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.04 | mm | 0.0202 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 10 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 19.26 | mm | 0.077 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
