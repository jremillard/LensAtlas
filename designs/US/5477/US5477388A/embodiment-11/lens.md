# Camera lens, 10 elements, 100 mm, f/1.8

- lens: US5477388A/embodiment-11
- source: US5477388A
- example: Embodiment 11, in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 1.8
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Nikon corporation from the patent "Inverse telescopic wide angle lens". It has 10
elements and 2 aspheric surfaces. The focal length is 100 mm at f/1.8, with a half field of 42
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 5.2085 behind surface 10, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 166.398 | 10 | 1.6968 / 55.6 | element 1 |
| 2 | 50.119 | 35 | air | asphere |
| 3 | 226.84 | 12.5 | 1.62041 / 60.1 | element 2 |
| 4 | 75.799 | 70.833 | 1.7495 / 35.2 | element 3 |
| 5 | -798.914 | 3 | air |  |
| 6 | 607.693 | 7.5 | 1.7495 / 35.2 | element 4 |
| 7 | 77.846 | 25 | 1.713 / 53.9 | element 5 |
| 8 | -1430.331 | 29.167 | air |  |
| 9 | 317.55 | 8.333 | 1.75692 / 31.6 | element 6 |
| 10 | 164.697 | 10.417 | air |  |
| 11 | -1178.677 | 25.833 | 1.64006 / 60 | element 7 |
| 12 | -64.71 | 7.5 | 1.7552 / 27.6 | element 8 |
| 13 | -129.205 | 0.833 | air | asphere |
| 14 | -392.316 | 12.5 | 1.7481 / 52.3 | element 9 |
| 15 | -158.645 | 0.833 | air |  |
| 16 | 48325.827 | 12.5 | 1.6968 / 55.6 | element 10 |
| 17 | -370.156 | 158.342 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.473 | 4.7689E-08 | 0 |
| 13 | 0 | 2.1013E-08 | -2.6774E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | lens table of Embodiment 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
