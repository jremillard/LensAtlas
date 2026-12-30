# Zoom lens, 11 elements, 38.8217 to 110.5581 mm, f/4 to 8

- lens: US5666229A/embodiment-26
- source: US5666229A
- example: Embodiment 26, in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 38.8217 to 110.5581
- f_number: 4 to 8
- half_field_deg: 28.9 to 10.8
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Variable focal length optical system". It has 11
elements and one aspheric surface. The focal length is 38.8217 to 110.5581 mm at f/4 to 8, with a
half field of 28.9 to 10.8 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d8 | d10 | d14 | d20 |
|---|---|---|---|---|---|---|---|---|
| 1 | 38.8217 | 4 | 28.9 | 2.0093 | 3.5163 | 2.7628 | 13.8392 | 9.2758 |
| 2 | 75.3325 | 6.3 | 15.6 | 11.3819 | 1.9748 | 4.3044 | 5.4268 | 31.8273 |
| 3 | 110.5581 | 8 | 10.8 | 17.2253 | 1.0047 | 5.2745 | 1.6326 | 49.9987 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50.8321 | 3.767 | 1.5186 / 69.98 | element 1 |
| 2 | -42.7845 | 1.507 | 1.86074 / 23.01 | element 2 |
| 3 | -77.3101 | d3 | air |  |
| 4 | -24.574 | 1.256 | 1.7481 / 52.3 | element 3 |
| 5 | 28.8867 | 2.399 | 1.80518 / 25.35 | element 4 |
| 6 | -57.6325 | 0.867 | air |  |
| 7 | -20.7985 | 1.256 | 1.81474 / 37.03 | element 5, asphere |
| 8 | -70.4325 | d8 | air |  |
| 9 | 121.903 | 1.884 | 1.62041 / 60.14 | element 6 |
| 10 | -24.5523 | d10 | air |  |
| 11 | infinity | 1.884 | air | stop |
| 12 | 26.033 | 3.265 | 1.53996 / 59.6 | element 7 |
| 13 | -13.392 | 1.256 | 1.80518 / 25.35 | element 8 |
| 14 | -32.2562 | d14 | air |  |
| 15 | -53.9376 | 3.14 | 1.80518 / 25.35 | element 9 |
| 16 | -19.7511 | 1.236 | air |  |
| 17 | -26.7343 | 1.256 | 1.84042 / 43.35 | element 10 |
| 18 | -70.9049 | 3.902 | air |  |
| 19 | -13.3254 | 1.507 | 1.77279 / 49.45 | element 11 |
| 20 | -69.2724 | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0 | 1.532E-05 | 5.645E-08 | -2.664E-09 | 2.089E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 38.8217 | mm | 0.155 | printed | lens table of Embodiment 26 in text.md |
| f_2 | focal length | position 2 | 75.3325 | mm | 0.301 | printed | lens table of Embodiment 26 in text.md |
| f_3 | focal length | position 3 | 110.5581 | mm | 0.442 | printed | lens table of Embodiment 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
