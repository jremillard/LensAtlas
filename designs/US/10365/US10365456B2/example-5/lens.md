# Camera lens, 7 elements, 4.522 mm

- lens: US10365456B2/example-5
- source: US10365456B2
- example: Example 5, in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.522
- f_number: not given
- half_field_deg: 36.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Lens module". It has 7
elements with 14 aspheric surfaces. The focal length is 4.522 mm, with a half field of 36.8
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.05 in front of surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 36.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.004 | 0.44 | 1.544 / 56.1 | element 1, asphere |
| 2 | 9.413 | 0.102 | air | asphere |
| 3 | 5.035 | 0.22 | 1.635 / 24 | element 2, asphere |
| 4 | 2.52 | 0.305 | air | asphere |
| 5 | 4.272 | 0.481 | 1.544 / 56.1 | element 3, asphere |
| 6 | -18.245 | 0.322 | air | asphere |
| 7 | -2.964 | 0.262 | 1.635 / 24 | element 4, asphere |
| 8 | -2.883 | 0.125 | air | asphere |
| 9 | -2.348 | 0.329 | 1.544 / 56.1 | element 5, asphere |
| 10 | -1.975 | 0.15 | air | asphere |
| 11 | 5.085 | 0.581 | 1.635 / 24 | element 6, asphere |
| 12 | 2.965 | 0.516 | air | asphere |
| 13 | 2.794 | 0.5 | 1.544 / 56.1 | element 7, asphere |
| 14 | 1.494 | 0.317 | air | asphere |
| 15 | infinity | 0.3 | 1.517 / 64.2 |  |
| 16 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -1.6E-02 | 7E-03 | -6.3E-02 | 7.3E-02 | -6.3E-02 | 1.2E-02 |
| 2 | 0 | -1.41E-01 | 2.45E-01 | -3.69E-01 | 2.86E-01 | -1.25E-01 | 1.8E-02 |
| 3 | 0 | -2.55E-01 | 5.26E-01 | -6.43E-01 | 4.74E-01 | -1.71E-01 | 2.1E-02 |
| 4 | -10.054 | -1.2E-01 | 3.24E-01 | -3.54E-01 | 2.2E-01 | -4.8E-02 | 0 |
| 5 | 0 | -1.03E-01 | 6E-03 | -2.8E-02 | 2.2E-02 | -2E-02 | 1.5E-02 |
| 6 | 0 | -6.8E-02 | -2.6E-02 | 1.1E-02 | -1.8E-02 | 2.3E-02 | -9E-03 |
| 7 | -2.42 | -2.1E-02 | 3.2E-02 | -1.6E-02 | 1.1E-02 | 1E-03 | -1E-03 |
| 8 | -0.992 | -1.8E-02 | 2.9E-02 | -1.1E-02 | -1E-03 | 2E-03 | 0 |
| 9 | 0.398 | 6.7E-02 | 7E-03 | -2E-03 | 1E-03 | -1E-03 | 0 |
| 10 | -0.449 | 4.1E-02 | 2.4E-02 | 5E-03 | -5E-03 | 0 | 0 |
| 11 | 0 | -1.03E-01 | 4E-03 | 1.6E-02 | -1.1E-02 | 2E-03 | 0 |
| 12 | 0 | -1.18E-01 | 2.8E-02 | -3E-03 | 0 | 0 | 0 |
| 13 | -21.513 | -1.41E-01 | 2.5E-02 | 4E-03 | 1E-03 | 0 | 0 |
| 14 | -6.544 | -8.7E-02 | 2.6E-02 | -5E-03 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.522 | mm | 0.0181 | printed | text.md |
| bf | paraxial focus from the last surface of the table |  | 0.503 | mm | 0.09 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The stop was added in the second check from the text of the patent.
- Three misprints of the aspheric table were corrected: the 8th-order term of surface 4 (printed
  0.354) and the 10th-order term of surface 6 (printed 0.018) lack their minus signs, as examples 2
  and 3 show, and the 4th-order term of surface 1 is printed as -0.036 instead of -0.016. With all
  three real rays focus sharply over the whole field.
- The focal length is printed in the text; the half field is half of the angle ANG that follows from
  condition 8 of Table 15 (ANG divided by the focal length).
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 1 to 14 were missing or had been read wrongly.
