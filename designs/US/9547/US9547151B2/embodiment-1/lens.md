# Miniature camera lens, 6 elements, 6.7 mm, f/1.89

- lens: US9547151B2/embodiment-1
- source: US9547151B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7
- f_number: 1.89
- half_field_deg: 34.23
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Imaging lens system and
electronic apparatus employing the same". It has 6 elements and 9 aspheric surfaces. The focal
length is 6.7 mm at f/1.89.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.23 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.162 | 1.323 | 1.544 / 56.09 | element 1, asphere |
| 2 | -13.554 | 0.112 | air | stop, asphere |
| 3 | 7.434 | 0.5 | 1.643 / 22.4 | element 2, asphere |
| 4 | 3.012 | 0.796 | air | asphere |
| 5 | -15.922 | 0.8 | 1.544 / 56.09 | element 3, asphere |
| 6 | -4.373 | 0.05 | air | asphere |
| 7 | -3.819 | 0.6 | 1.636 / 23.9 | element 4 |
| 8 | -4.936 | 0.05 | air |  |
| 9 | -5.643 | 1.025 | 1.544 / 56.09 | element 5 |
| 10 | -6.332 | 0.491 | air | asphere |
| 11 | 3.286 | 1.415 | 1.544 / 56.09 | element 6, asphere |
| 12 | 2.315 | 0.85 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.578 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -0.142 | 6.22E-04 | -1.43E-03 | 5.67E-04 | -1.34E-04 | 0 | 0 |
| 2 | -74.3 | 1.03E-03 | 2.65E-03 | -2.3E-03 | 5.42E-04 | -5.78E-05 | 0 |
| 3 | 9.54 | -1.56E-02 | 1.11E-02 | -4.87E-03 | 9.57E-04 | -7.64E-05 | 0 |
| 4 | 0 | -2.23E-02 | 1.14E-02 | -2.91E-03 | 3.28E-04 | 0 | 0 |
| 5 | 85.7 | -2.53E-02 | 5.1E-03 | -1.44E-03 | 4.35E-04 | 0 | 0 |
| 6 | 1.67 | -2.66E-02 | 7.27E-03 | -1.46E-03 | 2.48E-04 | 0 | 0 |
| 10 | -1.28 | -1.09E-02 | 3.24E-03 | -6.87E-04 | 8.36E-05 | -3.85E-06 | 0 |
| 11 | -5.91 | -2.28E-02 | 1.59E-03 | 1.88E-05 | -3.93E-06 | 3.77E-09 | 3.89E-09 |
| 12 | -1.95 | -2.35E-02 | 2.72E-03 | -2.05E-04 | 8.27E-06 | -1.34E-07 | 1.2E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7 | mm | 0.051 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- F-number and half field are from Table 12 of the patent, which lists all five embodiments.
