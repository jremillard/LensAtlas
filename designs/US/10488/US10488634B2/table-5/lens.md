# Wide-angle lens, 3 elements, 1 mm, f/2.8

- lens: US10488634B2/table-5
- source: US10488634B2
- example: TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 2.8
- half_field_deg: 80.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/2.8, with a half field of 80.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.94 from surface 1.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 80.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.41 | 1.53110 / 56.00 | element 1 |
| 2 | 0.690 | 0.69 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 3.267 | 1.26 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.196 | 0.14 | air | asphere |
| 7 | 4.069 | 1.34 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.191 | 1.47 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.833 | 1.05597E-02 | -3.16719E-02 | -8.59068E-02 |
| 5 | 0 | 8.14672E-03 | -4.89068E-02 | -8.55631E-01 |
| 6 | 0 | 7.35158E-02 | -1.32619E-03 | -3.59462E-04 |
| 7 | 0 | -1.99401E-03 | 7.36079E-03 | -2.45849E-03 |
| 8 | 0 | 4.06819E-02 | 3.25297E-02 | -4.02299E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.0108 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent gives 1.18 mm as image height at the edge of the field. The chief ray at the half field
  lands at 1.319 mm.
- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
