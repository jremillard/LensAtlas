# Wide-angle lens, 3 elements, 1 mm, f/3.5

- lens: US10488634B2/table-9
- source: US10488634B2
- example: TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 3.5
- half_field_deg: 85.05
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by OLYMPUS CORPORATION from the patent "Image pickup apparatus and optical
apparatus using the same". It has 3 elements and 5 aspheric surfaces. The focal length is 1 mm at
f/3.5, with a half field of 85.05 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 17.88 from surface 1.
- Stop: surface 3.
- F-number 3.5 (focal length divided by entrance pupil diameter).
- Half field: 85.05 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.315 | 0.43 | 1.63500 / 23.89 | element 1 |
| 2 | 0.722 | 0.7 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | infinity | 0.07 | air |  |
| 5 | 4.325 | 1.37 | 1.53110 / 56.00 | element 2, asphere |
| 6 | -1.318 | 0.14 | air | asphere |
| 7 | 4.333 | 0.92 | 1.53110 / 56.00 | element 3, asphere |
| 8 | -2.231 | 1.92 | air | asphere |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | -0.899 | 9.77892E-04 | -5.06002E-03 | -6.74103E-04 |
| 5 | 0 | 1.54212E-03 | -5.97042E-03 | -1.67049E-01 |
| 6 | 0 | 2.88841E-02 | -4.18197E-04 | -6.11254E-04 |
| 7 | 0 | 1.46958E-03 | 3.50809E-05 | 8.51036E-06 |
| 8 | 0 | 5.14758E-02 | 1.49594E-02 | -9.56756E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.00557 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
