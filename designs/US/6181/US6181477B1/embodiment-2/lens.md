# Miniature camera lens, 2 elements, 2.8 mm, f/2.45

- lens: US6181477B1/embodiment-2
- source: US6181477B1
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 2
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.8
- f_number: 2.45
- half_field_deg: 28.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens". It has 2 elements and 4
aspheric surfaces. The focal length is 2.8 mm at f/2.45, with a half field of 28.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.259 | 0.7 | 1.8061 / 40.9 | element 1, asphere |
| 2 | 4.187 | 0.25 | air | asphere |
| 3 | infinity | 0.37 | air | stop |
| 4 | -1.862 | 1.14 | 1.713 / 53.8 | element 2, asphere |
| 5 | -1.2 | 0.64 | air | asphere |
| 6 | infinity | 2.34 | 1.5168 / 64.2 |  |
| 7 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 5.65682E-02 | -4.3467E-02 | 6.12345E-02 | -2.41562E-02 |
| 2 | 0 | 1.21056E-01 | -2.33749E-01 | 5.8E-01 | -5.23491E-01 |
| 4 | 0 | -2.54885E-01 | 1.14087E+00 | -6.49698E+00 | 1.01318E+01 |
| 5 | 0 | 3.08026E-02 | -1.15545E-01 | 3.12976E-01 | -2.96686E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.8 | mm | 0.051 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
