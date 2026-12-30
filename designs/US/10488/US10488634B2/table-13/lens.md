# Wide-angle lens, 3 elements, 1 mm, f/3

- lens: US10488634B2/table-13
- source: US10488634B2
- example: TABLE-US-00013 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 70.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3, with a half field of 70.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15.77 from surface 1.
- Stop: surface 3.
- F-number 3 (focal length divided by entrance pupil diameter).
- Half field: 70.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.206 | 0.38 | 1.53110 / 56.00 | element 1 |
| 2 | 0.705 | 0.61 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.06 | air |  |
| 5 | 4.298 | 1.12 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.154 | 0.13 | air | asphere |
| 7 | 3.599 | 1 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.072 | 1.52 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.918 | -1.32212E-02 | -7.35911E-03 | 7.05245E-02 |
| 5 | 0 | 2.12156E-02 | -8.0956E-03 | -7.00139E-01 |
| 6 | 0 | 5.90494E-02 | -1.96648E-03 | -9.79756E-04 |
| 7 | 0 | 3.54593E-03 | 1.01067E-04 | -2.90657E-03 |
| 8 | 0 | 8.06196E-02 | 1.53753E-02 | -7.25261E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00681 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 70.4 deg | 1.21 | mm | 0.0242 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
