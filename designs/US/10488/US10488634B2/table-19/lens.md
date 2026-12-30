# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10488634B2/table-19
- source: US10488634B2
- example: TABLE-US-00019 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 82.25
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 82.25 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.72 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 82.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.354 | 0.4 | 1.53110 / 56.00 | element 1 |
| 2 | 0.666 | 0.67 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.07 | air |  |
| 5 | 4.153 | 1.2 | 1.49236 / 57.87 | element 2, asphere |
| 6 | -1.211 | 0.13 | air | asphere |
| 7 | 3.740 | 0.78 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.157 | 1.84 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.932 | -1.28678E-02 | 1.70338E-04 | 4.7982E-04 |
| 5 | 0 | 2.87621E-02 | 4.4794E-02 | -6.84604E-01 |
| 6 | 0 | 3.62231E-02 | 2.0123E-04 | -1.15212E-03 |
| 7 | 0 | 5.45123E-03 | 5.08414E-04 | 3.46227E-04 |
| 8 | 0 | 6.85242E-02 | 1.59451E-02 | 2.78202E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00531 | printed | TABLE-US-00019 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.25 deg | 1.3 | mm | 0.026 | printed | TABLE-US-00019 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
