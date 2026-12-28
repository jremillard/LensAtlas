# Miniature camera lens, 5 elements, 1.91 mm, f/2.45

- lens: US8934180B2/embodiment-3
- source: US8934180B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: 2.45
- half_field_deg: 42.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Image capturing lens system".
It has 5 elements and 10 aspheric surfaces. The focal length is 1.91 mm at f/2.45, with a half field
of 42.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.042 | air | stop |
| 2 | 1.311 | 0.343 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.36 | 0.079 | air | asphere |
| 4 | -3.391 | 0.309 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.489 | 0.181 | air | asphere |
| 6 | -0.631 | 0.22 | 1.64 / 23.3 | element 3, asphere |
| 7 | -1.166 | 0.03 | air | asphere |
| 8 | -1.945 | 0.268 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.106 | 0.06 | air | asphere |
| 10 | 0.626 | 0.32 | 1.544 / 55.9 | element 5, asphere |
| 11 | 0.487 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.1704 | 1.4799E-01 | -2.1188E+00 | 6.7956E+00 | -2.9551E+01 | 5.3864E+00 | -3.2247E+01 | 0 |
| 3 | -1 | -8.5052E-01 | -1.5278E+00 | -7.4692E-01 | 3.9841E+00 | -4.6624E+01 | 6.0611E+01 | 0 |
| 4 | -1.0181 | -8.8327E-01 | 6.8418E-01 | -2.8337E+01 | 1.8399E+02 | -5.5176E+02 | 6.7767E+02 | 0 |
| 5 | -27.625 | -1.504E+00 | 1.0712E+00 | -3.4472E+00 | 1.2209E+01 | 2.9534E+00 | -1.3722E+01 | 0 |
| 6 | -1.1527 | -2.0581E+00 | 5.4641E+00 | -2.9603E+00 | 3.4737E+01 | -1.1626E+02 | 1.0991E+02 | 0 |
| 7 | -2.8007 | -1.3338E+00 | 3.2707E+00 | -6.1232E-01 | -2.0662E+00 | 4.4972E+00 | -3.5919E+00 | 0 |
| 8 | -27.254 | 2.5162E+00 | -1.1448E+01 | 3.4601E+01 | -7.3631E+01 | 8.8531E+01 | -4.4757E+01 | 0 |
| 9 | -1.2199 | 2.4586E+00 | -4.4087E+00 | 2.3846E+00 | 2.0821E+00 | -3.6491E+00 | 1.8248E+00 | -3.0814E-01 |
| 10 | -1.6392 | -1.3523E+00 | 2.8451E+00 | -4.1899E+00 | 3.7297E+00 | -1.916E+00 | 5.2744E-01 | -6.0354E-02 |
| 11 | -3.5223 | -4.7562E-01 | 8.1006E-01 | -1.0575E+00 | 7.9821E-01 | -3.4353E-01 | 7.7835E-02 | -7.0205E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.11 | mm | 0.0169 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.61 | mm | 0.0369 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -2.56 | mm | 0.0205 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.23 | mm | 0.0338 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -21.87 | mm | 0.175 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element5` (calculated -21.3457): element is nearly afocal; the radii printed
  to 3 decimals give -21.35, within their rounding of -21.87.
