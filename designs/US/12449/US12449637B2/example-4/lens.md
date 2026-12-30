# Miniature camera lens, 3 elements, 1.21 mm, f/0.98

- lens: US12449637B2/example-4
- source: US12449637B2
- example: Example 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1.21
- f_number: 0.98
- half_field_deg: 43.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by NEWMAX TECHNOLOGY CO., LTD. from the patent "Optical lens assembly". It
has 3 elements and 6 aspheric surfaces. The focal length is 1.21 mm at f/0.98, with a half field of
43.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 800 from surface 1.
- Stop: surface 3.
- F-number 0.98 (focal length divided by entrance pupil diameter).
- Half field: 43.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -0.749 | 0.252 | 1.64 / 22.47 | element 1, asphere |
| 2 | -0.890 | 0.359 | air | asphere |
| 3 | infinity | -0.137 | air | stop |
| 4 | 2.514 | 1.62 | 1.67 / 19.24 | element 2, asphere |
| 5 | -1.382 | 0.034 | air | asphere |
| 6 | 1.116 | 0.315 | 1.64 / 22.47 | element 3, asphere |
| 7 | 1.237 | 0.366 | air | asphere |
| 8 | infinity | 0.21 | 1.52 / 64.20 | filter or cover glass |
| 9 | infinity | 0.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.435 | 5.6891E-01 | -5.9888E-01 | 4.9201E-01 | -3.0509E-01 | 1.473E-01 | -5.7423E-02 | 1.1154E-02 |
| 2 | -4.9632 | 8.8331E-01 | -4.6383E-01 | -3.9631E-01 | 1.6702E+00 | -1.6964E+00 | 1.0889E+00 | -5.2784E-01 |
| 4 | 4.8028 | 4.6958E-01 | -9.8439E-01 | -3E-01 | 2.6298E+00 | -1.1576E+00 | -4.4583E+00 | 3.9644E+00 |
| 5 | -0.39759 | -7.9808E-02 | 5.0375E-02 | 4.3085E-02 | -7.9408E-02 | 2.1878E-02 | 1.0021E-02 | -7.4394E-03 |
| 6 | -14.179 | 5.8215E-01 | -1.6081E+00 | 8.1621E-01 | 8.5874E-01 | -1.0176E+00 | -1.2863E+00 | 9.9248E-01 |
| 7 | 0.24956 | 1.9228E-01 | -1.5816E+00 | 2.3761E+00 | -2.2869E+00 | 8.1667E-01 | 2.6861E-01 | -2.0496E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.21 | mm | 0.0563 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals, so the focal length that follows from the table
  (1.165 mm) can differ a little from the printed one.
- A8 of surface 4 is printed as 2.6298E+00, the same number as A10 below it. That is a misprint:
  with it the rays do not meet anywhere in the field. The value -3E-01 is not in the patent. It was
  found by tracing: only near it do the rays of the whole field meet, within 0.01 mm at full
  aperture, with the indices for 940 nm (1.620, 1.642 and 1.508), the design wavelength.
