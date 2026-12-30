# Miniature camera lens, 3 elements, 1 mm, f/2.8

- lens: US10634883B2/table-5
- source: US10634883B2
- example: TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 82.35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/2.8, with a half field of 82.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 18.10 from surface 1.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 82.35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.43 | 1.53110 / 56.00 | element 1 |
| 2 | 0.929 | 1.16 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 3.609 | 0.97 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.173 | 0.07 | air | asphere |
| 7 | -7.247 | 0.73 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.548 | 1.75 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.5 | -3.3189E-02 | -1.13368E-01 | 1.39055E-04 |
| 5 | 0 | 1.95876E-02 | -2.12951E-02 | -1.11798E-01 |
| 6 | 0 | 1.53307E-01 | -6.13653E-02 | 7.22583E-03 |
| 7 | 0 | -1.16364E-02 | 3.51729E-02 | 4.67815E-03 |
| 8 | 0 | 3.89194E-02 | 4.37327E-02 | 3.13471E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0054 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.35 deg | 1.37 | mm | 0.0274 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
