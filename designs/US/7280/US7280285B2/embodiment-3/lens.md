# Projection lens, 9 elements, 1 mm, f/2.4

- lens: US7280285B2/embodiment-3
- source: US7280285B2
- example: Embodiment 3, in text.md
- type: projection lens
- elements: 9
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 2.4
- half_field_deg: 44.6
- wavelength_um: 0.5876
- reading: program

## Description

A projection lens by Fujinon Corporation from the patent "Projection lens and projection display
device using the same". It has 9 elements and 4 aspheric surfaces. The focal length is 1 mm at
f/2.4, with a half field of 44.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 44.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 59.739 | 0.399 | 1.49018 / 57.8 | element 1, asphere |
| 2 | 10.725 | 0.431 | air | asphere |
| 3 | 3.984 | 0.208 | 1.80518 / 25.4 | element 2 |
| 4 | 2.153 | 1.099 | air |  |
| 5 | -20.852 | 0.177 | 1.51633 / 64.1 | element 3 |
| 6 | 2.449 | 5.25 | air |  |
| 7 | 3.068 | 0.375 | 1.84666 / 23.8 | element 4 |
| 8 | 26.959 | 1.468 | air |  |
| 9 | -3.715 | 0.136 | 1.49018 / 57.8 | element 5, asphere |
| 10 | -2.975 | 0.114 | air | asphere |
| 11 | -7.17 | 0.416 | 1.48749 / 70.2 | element 6 |
| 12 | -1.908 | 0.091 | 1.78472 / 25.7 | element 7 |
| 13 | 2.555 | 0.884 | 1.497 / 81.6 | element 8 |
| 14 | -2.472 | 0.028 | air |  |
| 15 | 5.022 | 0.895 | 1.48749 / 70.2 | element 9 |
| 16 | -2.856 | 0.78 | air |  |
| 17 | infinity | 3.126 | 1.51633 / 64.1 |  |
| 18 | infinity | 0.046 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 8.2627516E-03 | 1.4797301E-02 | -6.7205397E-04 | -1.5190674E-03 | 4.3216019E-05 | 1.3892431E-04 | -2.6166104E-06 |
| 2 | -0.2642767 | 9.6314031E-03 | 1.0361301E-02 | 1.7387716E-04 | -1.4989853E-03 | -9.2767552E-05 | 4.0030437E-05 | 7.249874E-06 |
| 9 | -3.8106243 | -9.7464729E-03 | 5.4571598E-02 | 1.491598E-02 | 1.9380746E-02 | 5.4474407E-03 | -1.1446385E-02 | -5.2242157E-03 |
| 10 | 2.5403242 | -6.0864393E-03 | 9.7297726E-02 | 3.2641049E-02 | 1.6375459E-02 | 2.6614201E-03 | -1.0284428E-03 | -4.735812E-03 |

| surface | A10 | A11 | A12 | A13 |
|---|---|---|---|---|
| 1 | -7.6804902E-06 | -2.1968786E-07 | 3.9341488E-07 | 8.9165715E-10 |
| 2 | 6.0518944E-06 | 2.058672E-06 | -9.5364949E-07 | -5.4097317E-09 |
| 9 | -2.0057168E-03 | 2.9105509E-03 | -4.4212375E-03 | -1.7520006E-04 |
| 10 | -4.7522928E-03 | -5.5801735E-03 | 2.4559171E-03 | -7.3955372E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The text says that the figure of this embodiment does not show the position of the stop.
