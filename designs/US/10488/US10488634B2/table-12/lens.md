# Wide-angle lens, 3 elements, 1 mm, f/3

- lens: US10488634B2/table-12
- source: US10488634B2
- example: TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3
- half_field_deg: 84.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3, with a half field of 84.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 16.73 from surface 1.
- Stop: surface 3.
- F-number 3 (focal length divided by entrance pupil diameter).
- Half field: 84.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 30.585 | 0.4 | 1.53110 / 56.00 | element 1 |
| 2 | 0.720 | 0.66 | air | asphere |
| 3 | infinity | 0.07 | air | stop |
| 4 | infinity | 0.07 | air |  |
| 5 | 4.602 | 1.2 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.223 | 0.13 | air | asphere |
| 7 | 3.653 | 0.88 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.167 | 1.65 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.9 | -3.34894E-03 | -9.01754E-03 | -3.48473E-04 |
| 5 | 0 | 1.83069E-02 | -1.54165E-02 | -5.0177E-02 |
| 6 | 0 | 5.03068E-02 | 1.89802E-07 | 2.33732E-05 |
| 7 | 0 | 2.72172E-03 | 1.72705E-04 | -1.3033E-03 |
| 8 | 0 | 6.78907E-02 | 1.14818E-02 | -8.26989E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00692 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 84.2 deg | 1.3 | mm | 0.026 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
