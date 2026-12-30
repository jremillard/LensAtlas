# Camera lens, 7 elements, 1.85 mm, f/2.05

- lens: US10185126B2/example-2
- source: US10185126B2
- example: Example 2, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.85
- f_number: 2.05
- half_field_deg: 75
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 2 aspheric surfaces. The focal length is 1.85 mm at f/2.05, with a half field of
75 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 75 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13 | 0.7 | 1.772 / 49.6 | element 1 |
| 2 | 3.3 | 1.76 | air |  |
| 3 | 14.96 | 0.49 | 1.516 / 64.2 | element 2 |
| 4 | 2.99 | 1.85 | air |  |
| 5 | -5.17 | 2.53 | 1.804 / 46.5 | element 3 |
| 6 | -8.51 | 0.15 | air |  |
| 7 | 6.03 | 2.1 | 1.749 / 35 | element 4 |
| 8 | -19.99 | 0.63 | air |  |
| 9 | infinity | 1.24 | air | stop |
| 10 | 4.51 | 2.2 | 1.612 / 58.6 | element 5 |
| 11 | -3 | 0 | air |  |
| 12 | -3 | 0.5 | 1.805 / 25.4 | element 6 |
| 13 | 8.77 | 0.7 | air |  |
| 14 | 4.76 | 2.22 | 1.618 / 63.8 | element 7, asphere |
| 15 | -6.23 | 1 | air | asphere |
| 16 | infinity | 0.8 | 1.516 / 64.2 |  |
| 17 | infinity | 1.07 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 14 | -3.814743 | -3.692E-03 | 8.36E-04 | -2.29E-04 | 1.7E-05 |
| 15 | -29.576662 | -1.3405E-02 | 2.777E-03 | -3.9E-04 | 2.1E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.85 | mm | 0.00842 | printed | text.md |
| bf | paraxial focus from the last surface of the table |  | 1.07 | mm | 0.037 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- The F-number, the field and the focal length were added in the second check from the text of the
  patent.
- The aspheric table was read again from the text of the patent in the second check: values of
  surfaces 14 and 15 were missing or had been read wrongly.
