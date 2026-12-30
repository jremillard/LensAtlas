# Miniature camera lens, 4 elements, 4.86 mm, f/2.2

- lens: US9207365B2/example-6
- source: US9207365B2
- example: Example 6, in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.86
- f_number: 2.2
- half_field_deg: 30.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kabushiki Kaisha Toshiba from the patent "Imaging lens and solid state
imaging device". It has 4 elements and 8 aspheric surfaces. The focal length is 4.86 mm at f/2.2,
with a half field of 30.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 30.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.18594 | 0.98245 | 1.54414 / 55.98 | element 1, asphere |
| 2 | 62.07713 | 0.15503 | air | asphere |
| 3 | 6.14648 | 0.44849 | 1.63193 / 23.33 | element 2, asphere |
| 4 | 3.05749 | 0.80591 | air | asphere |
| 5 | -5.51893 | 0.88207 | 1.54413 / 55.98 | element 3, asphere |
| 6 | -1.47215 | 0.06407 | air | asphere |
| 7 | 23.17694 | 0.79186 | 1.53438 / 56.2 | element 4, asphere |
| 8 | 1.53405 | 1.15637 | air | asphere |
| 9 | infinity | 0.15 | 1.45844 / 67.83 |  |
| 10 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.07392069 | 1.78713E-02 | -1.135135E-02 | 2.02324E-03 | -2.27321E-03 | -4.1114E-04 | -3.8203E-04 |
| 2 | -1732.25993 | -6.294481E-02 | -1.786001E-02 | 1.531758E-02 | -4.04588E-03 | -4.4407E-04 | 0 |
| 3 | 3.1215632 | -6.908884E-02 | 1.053542E-02 | -3.486516E-02 | 5.625665E-02 | -2.629561E-02 | 4.12059E-03 |
| 4 | -0.06758017 | 3.5316E-03 | 6.17328E-03 | -9.10029E-03 | 6.06197E-03 | 7.25369E-03 | -3.44835E-03 |
| 5 | 12.48362898 | 6.149396E-02 | -1.933284E-02 | 1.415655E-02 | -5.79223E-03 | 3.2084E-04 | 2.5107E-04 |
| 6 | -5.43637748 | -2.276699E-02 | 1.935475E-02 | 1.71344E-03 | -1.40564E-03 | -2.822E-05 | 2.629E-05 |
| 7 | 102.12923568 | -7.425301E-02 | 7.86627E-03 | 4.14421E-03 | -1.55612E-03 | 1.9134E-04 | -6.5E-06 |
| 8 | -7.31317716 | -5.236823E-02 | 1.328854E-02 | -3.222E-03 | 4.1276E-04 | -2.174E-05 | -7E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.86 | mm | 0.0194 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Field: the patent prints ω = 30.6. It is the half angle: the full field of 61 degrees is usual for
  a telephone camera.
