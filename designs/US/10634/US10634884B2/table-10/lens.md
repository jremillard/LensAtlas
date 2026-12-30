# Wide-angle lens, 3 elements, 1.0069 mm, f/2.86

- lens: US10634884B2/table-10
- source: US10634884B2
- example: TABLE-US-00010 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.0069
- f_number: 2.86
- half_field_deg: 76.61
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 2 aspheric surfaces. The focal length is 1.0069 mm
at f/2.86, with a half field of 76.61 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.16 from surface 1.
- Stop: surface 5.
- F-number 2.86 (focal length divided by entrance pupil diameter).
- Half field: 76.61 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.155 | 0.47 | 1.53110 / 56.00 | element 1 |
| 2 | 0.811 | 0.85 | air | conic |
| 3 | 1.220 | 1.14 | 1.63600 / 23.90 | element 2, asphere |
| 4 | -10.502 | 0.12 | air |  |
| 5 | infinity | 0.07 | air | stop |
| 6 | infinity | 0.12 | air |  |
| 7 | 1.755 | 0.72 | 1.53110 / 56.00 | element 3 |
| 8 | -1.658 | 1.09 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -0.6 | 0 | 0 |
| 3 | 0 | -1.51681E-01 | -8.40436E-02 |
| 8 | 0 | -1.77567E-01 | 4.54011E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0069 | mm | 0.00403 | printed | TABLE-US-00010 or the text next to it |
| ih | image height of the chief ray, magnitude | 76.61 deg | 1.23 | mm | 0.0345 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
