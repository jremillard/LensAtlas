# Miniature camera lens, 6 elements, 2.07 mm, f/1.95

- lens: US9817215B2/table-7
- source: US9817215B2
- example: Table 7, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.07
- f_number: 1.95
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Photographing lens system
and photographing apparatus including the same". It has 6 elements and 12 aspheric surfaces. The
focal length is 2.07 mm at f/1.95.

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
| 1 | -20.2 | 0.442 | 1.545 / 56.1 | element 1, asphere |
| 2 | -5.575 | 0.2 | air | asphere |
| 3 | 1.7 | 0.229 | 1.651 / 21.5 | element 2, asphere |
| 4 | 1.467 | 0.125 | air | asphere |
| 5 | infinity | 0.028 | air | stop |
| 6 | 4.897 | 0.415 | 1.545 / 56.1 | element 3, asphere |
| 7 | -1.673 | 0.16 | air | asphere |
| 8 | -1.912 | 0.2 | 1.651 / 21.5 | element 4, asphere |
| 9 | -10.203 | 0.207 | air | asphere |
| 10 | -6.754 | 0.652 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.705 | 0.368 | air | asphere |
| 12 | 5.267 | 0.271 | 1.535 / 55.8 | element 6, asphere |
| 13 | 0.698 | 0.293 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.303 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 16.6 | 1.45E-01 | -7.85E-02 | 3.66E-02 | -1.07E-02 | -2.44E-03 | 6.93E-04 |
| 2 | -243 | 1.64E-01 | -1.38E-01 | -4.79E-03 | 9.93E-02 | -1.07E-01 | 3.92E-02 |
| 3 | 0.624 | -7.68E-02 | -7.73E-01 | 1.12E+00 | -8.05E-01 | 8.45E-01 | 1.35E-01 |
| 4 | 5.14 | -3.69E-01 | -9.75E-01 | 1.75E+00 | -2.36E+00 | -3.42E+00 | -8.51E-01 |
| 6 | 39.6 | -6.59E-02 | 2.28E-02 | -1.2E+00 | 4.22E+00 | -1.14E-01 | 2.08E-08 |
| 7 | 1.43 | 6.6E-03 | -4.82E-01 | -6.75E-02 | 1.47E+00 | -1.7E+00 | 1.74E+00 |
| 8 | 5.66 | 5.5E-02 | -7.87E-01 | 1.19E+00 | 1.19E+00 | -2.12E-01 | 4.26E-01 |
| 9 | 137 | 0 | -4.73E-01 | 7.29E-01 | -5.93E-01 | 7.19E-01 | -1.37E-01 |
| 10 | -34.6 | -2.98E-02 | 4.14E-02 | -1.33E-01 | 9.11E-02 | -5.89E-02 | 3.84E-02 |
| 11 | -0.834 | 4.42E-01 | -4.92E-01 | 4.75E-01 | -4.54E-02 | -1.23E-01 | 3.75E-02 |
| 12 | -7160 | -1.68E-01 | 7.06E-02 | -6.46E-03 | -2.34E-04 | -1.68E-04 | 3.97E-05 |
| 13 | -5.43 | -1.21E-01 | 6.6E-02 | -2.87E-02 | 6.71E-03 | -8.01E-04 | 4.93E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.07 | mm | 0.00828 | printed | lens table of Table 7 in text.md |
| ih | image height of the chief ray, magnitude | None deg | 0.047 | mm | 0.006 | printed | lens table of Table 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `ih` (calculated 2.1423). The
  patent means something else, or the number was misread.
