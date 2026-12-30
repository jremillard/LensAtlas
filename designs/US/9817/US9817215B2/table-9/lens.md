# Miniature camera lens, 6 elements, 2.07 mm, f/2.05

- lens: US9817215B2/table-9
- source: US9817215B2
- example: Table 9, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- f_number: 2.05
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus including the same". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.07 mm at f/2.05.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -4.841 | 0.376 | 1.545 / 56.1 | element 1, asphere |
| 2 | -5.019 | 0.03 | air | asphere |
| 3 | 1.179 | 0.46 | 1.565 / 39 | element 2, asphere |
| 4 | 1.315 | 0.15 | air | asphere |
| 5 | infinity | 0.03 | air | stop |
| 6 | 16.895 | 0.37 | 1.545 / 56.1 | element 3, asphere |
| 7 | -1.693 | 0.03 | air | asphere |
| 8 | -2.908 | 0.2 | 1.651 / 21.5 | element 4, asphere |
| 9 | -77.824 | 0.225 | air | asphere |
| 10 | -3.358 | 0.6 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.74 | 0.175 | air | asphere |
| 12 | 11.744 | 0.681 | 1.541 / 49 | element 6, asphere |
| 13 | 0.973 | 0.263 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -115 | 1.35E-01 | -9.14E-02 | 3.16E-02 | -7.74E-03 | 8.34E-04 | 3.01E-04 |
| 2 | -269 | 8.73E-02 | -1.12E-01 | 2.81E-03 | 1.1E-01 | -9.77E-02 | 2.95E-02 |
| 3 | 0.867 | -1.12E-01 | -5.92E-01 | 9.22E-01 | -1.1E+00 | 7.34E-01 | -1.72E-01 |
| 4 | 4.69 | -3.9E-01 | -3.57E-01 | 8.02E-01 | -6.67E+00 | -3.42E+00 | -8.51E-01 |
| 6 | 49 | -4.07E-02 | -2.28E-01 | -1.37E+00 | 5.99E+00 | -1.14E-01 | 1.49E-08 |
| 7 | 1.67 | -7.75E-02 | -1.43E+00 | -4.59E-01 | 6.58E+00 | -1.7E+00 | 1.74E+00 |
| 8 | 17.3 | -1.65E-01 | -1.75E+00 | 2.17E+00 | 5.04E+00 | -1.8E-01 | 4.26E-01 |
| 9 | 0 | -1.5E-01 | -5.62E-01 | 1.5E+00 | -1.48E+00 | 1.04E+00 | 1.27E-01 |
| 10 | 1.83 | 3.69E-02 | 2.01E-02 | -8.52E-02 | 1.46E-01 | 4.14E-02 | -7.58E-02 |
| 11 | -0.801 | 3.47E-01 | -3.97E-01 | 4.6E-01 | -5.57E-02 | -8.2E-02 | 1.72E-02 |
| 12 | -2200000 | -7.93E-02 | 1.07E-02 | 9.09E-03 | 2.74E-04 | -8.33E-04 | 4.76E-05 |
| 13 | -6.25 | -9.73E-02 | 6.18E-02 | -3.47E-02 | 1.07E-02 | -1.66E-03 | 1.04E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.00828 | printed | lens table of Table 9 in text.md |
| ih | image height of the chief ray, magnitude | None deg | 0.065 | mm | 0.006 | printed | lens table of Table 9 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 2.10008). The
  patent means something else, or the number was misread.
