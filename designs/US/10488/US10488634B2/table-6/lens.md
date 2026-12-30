# Wide-angle lens, 3 elements, 1 mm, f/2.8

- lens: US10488634B2/table-6
- source: US10488634B2
- example: TABLE-US-00006 in text.md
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

- Object at a distance of 17.01 from surface 1.
- Stop: surface 3.
- F-number 2.8 (focal length divided by entrance pupil diameter).
- Half field: 80.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 40.862 | 0.41 | 1.53110 / 56.00 | element 1 |
| 2 | 0.688 | 0.71 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.04 | air |  |
| 5 | 3.878 | 1.26 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.214 | 0.14 | air | asphere |
| 7 | 6.810 | 0.9 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -1.902 | 1.76 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.854 | 1.95794E-02 | -3.13316E-02 | -3.61411E-02 |
| 5 | 0 | -1.56137E-03 | -2.59638E-02 | -2.85807E-01 |
| 6 | 0 | 6.71372E-02 | -9.48013E-04 | -4.19508E-04 |
| 7 | 0 | 1.43546E-04 | -5.05785E-03 | -3.6619E-04 |
| 8 | 0 | 5.06637E-02 | 1.35514E-02 | -4.28145E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00936 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 80.3 deg | 1.3 | mm | 0.026 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
