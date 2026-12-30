# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10488634B2/table-11
- source: US10488634B2
- example: TABLE-US-00011 in text.md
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

- Object at a distance of 16.84 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 82.25 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.062 | 0.4 | 1.53110 / 56.00 | element 1 |
| 2 | 0.691 | 0.66 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.07 | air |  |
| 5 | 4.279 | 1.23 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.219 | 0.13 | air | asphere |
| 7 | 3.929 | 0.92 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.205 | 1.69 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.906 | -2.36512E-03 | -2.90489E-06 | -5.42733E-06 |
| 5 | 0 | 5.31947E-03 | 7.11363E-03 | -7.8171E-01 |
| 6 | 0 | 3.67604E-02 | -6.6812E-05 | -1.38305E-03 |
| 7 | 0 | 4.54657E-03 | 2.82928E-05 | 2.15239E-05 |
| 8 | 0 | 6.82817E-02 | 1.58918E-02 | 5.42154E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00565 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 82.25 deg | 1.31 | mm | 0.0262 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
