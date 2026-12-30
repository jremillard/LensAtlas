# Miniature camera lens, 7 elements, 4.255 mm, f/1.573

- lens: US11644647B2/example-3
- source: US11644647B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.255
- f_number: 1.573
- half_field_deg: 40.21
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system having seven lenses of various refractive powers". It has 7 elements and 14 aspheric
surfaces. The focal length is 4.255 mm at f/1.573, with a half field of 40.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 40.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.1102 | 0.4834 | 1.546 / 56.114 | element 1, asphere |
| 2 | 3.4162 | 0.135 | air | asphere |
| 3 | 3.0558 | 0.6301 | 1.546 / 56.114 | element 2, asphere |
| 4 | -15.1552 | 0.02 | air | asphere |
| 5 | 4.578 | 0.2 | 1.679 / 19.236 | element 3, stop, asphere |
| 6 | 2.2551 | 0.5241 | air | asphere |
| 7 | -1287.3355 | 0.303 | 1.679 / 19.236 | element 4, asphere |
| 8 | -1287.3355 | 0.1843 | air | asphere |
| 9 | 3.2433 | 0.2905 | 1.546 / 56.114 | element 5, asphere |
| 10 | 3.4026 | 0.2823 | air | asphere |
| 11 | 3.428 | 0.3922 | 1.679 / 19.236 | element 6, asphere |
| 12 | 2.7145 | 0.1579 | air | asphere |
| 13 | 1.5516 | 0.5459 | 1.537 / 53.955 | element 7, asphere |
| 14 | 1.3918 | 0.2466 | air | asphere |
| 15 | infinity | 0.11 | 1.519 / 64.166 |  |
| 16 | infinity | 0.679 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -7.5196 | 6.75E-02 | -6.98E-02 | 2.44E-02 | -5E-04 | -2.17E-02 | 2.06E-02 | -7.1E-03 |
| 2 | -19.661 | -1.51E-02 | -8.61E-02 | 4.13E-02 | 2.98E-02 | -3.9E-02 | 1.77E-02 | -3.6E-03 |
| 3 | 0.042 | -3.53E-02 | -3.5E-02 | 2.13E-02 | 1.18E-02 | 3.9E-02 | -6.37E-02 | 3.19E-02 |
| 4 | 0 | 1.38E-02 | -9.06E-02 | 7.7E-02 | 6.51E-02 | -1.861E-01 | 1.549E-01 | -5.88E-02 |
| 5 | -5.6502 | -6.74E-02 | 2.71E-02 | -9E-02 | 3.133E-01 | -4.772E-01 | 3.722E-01 | -1.445E-01 |
| 6 | 0.5327 | -9.5E-02 | 1.043E-01 | -1.591E-01 | 2.628E-01 | -3.071E-01 | 2.264E-01 | -9.23E-02 |
| 7 | 0 | -2.25E-02 | -1.48E-02 | -6.9E-02 | 2.153E-01 | -2.647E-01 | 1.59E-01 | -4.41E-02 |
| 8 | 0 | -1.4E-02 | -7.65E-02 | 1.75E-02 | 8.13E-02 | -9.77E-02 | 4.53E-02 | -7.6E-03 |
| 9 | -44.395 | 1.485E-01 | -2.238E-01 | 1.807E-01 | -1.245E-01 | 6.73E-02 | -2.62E-02 | 5.9E-03 |
| 10 | -4.0715 | -2.48E-02 | 3.77E-02 | -8.32E-02 | 7.17E-02 | -3.6E-02 | 1.07E-02 | -1.7E-03 |
| 11 | -1.1211 | 4.8E-03 | -1.328E-01 | 1.439E-01 | -1.087E-01 | 4.84E-02 | -1.19E-02 | 1.5E-03 |
| 12 | 0.0464 | -1.304E-01 | 6.07E-02 | -3.8E-02 | 1.25E-02 | -1.8E-03 | 4E-05 | 2E-05 |
| 13 | -0.795 | -4.234E-01 | 1.968E-01 | -5.85E-02 | 1.31E-02 | -2.3E-03 | 3E-04 | -3E-05 |
| 14 | -1.3233 | -2.821E-01 | 1.513E-01 | -6.44E-02 | 2.08E-02 | -4.8E-03 | 7E-04 | -7E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 8E-04 | 0 |
| 2 | 2E-04 | 0 |
| 3 | -5.7E-03 | 0 |
| 4 | 8.5E-03 | 0 |
| 5 | 2.23E-02 | 0 |
| 6 | 1.7E-02 | 0 |
| 7 | 3.8E-03 | 0 |
| 9 | -5E-04 | 0 |
| 10 | 1E-04 | 0 |
| 11 | -8E-05 | 0 |
| 12 | -2E-06 | 0 |
| 13 | 2E-06 | -4E-08 |
| 14 | 4E-06 | -8E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.255 | mm | 0.017 | printed | Table 59 in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.679 | mm | 0.085 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus sharply at the image plane that the printed distances give.
- Stop, focal length, F-number and field are from the text and Table 59 of the patent.
- The aspheric terms are printed with four decimals only. That is too coarse for the high terms:
  near the edge of the pupil and of the field the image is not sharp.
