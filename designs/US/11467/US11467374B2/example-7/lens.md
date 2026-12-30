# Wide-angle lens, 7 elements, 1.218 mm, f/2

- lens: US11467374B2/example-7
- source: US11467374B2
- example: Example 7, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.218
- f_number: 2
- half_field_deg: 53.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Fixed
focal length lens system and camera". It has 7 elements and 8 aspheric surfaces. The focal length is
1.218 mm at f/2, with a half field of 53.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 53.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.1332 | 0.8 | 1.8042 / 46.5 | element 1 |
| 2 | 4.9346 | 2.1362 | air |  |
| 3 | 3.0381 | 0.7 | 1.58913 / 61.3 | element 2, asphere |
| 4 | 1.1179 | 2.5937 | air | asphere |
| 5 | -3.1901 | 1.4971 | 1.68893 / 31.1 | element 3, asphere |
| 6 | -2.4456 | 0.8971 | air | asphere |
| 7 | infinity | 0.3305 | air | stop |
| 8 | 7.791 | 1.8255 | 1.618 / 63.4 | element 4 |
| 9 | -3.2705 | 0.2044 | air |  |
| 10 | -38.2081 | 0.7 | 1.68893 / 31.1 | element 5, asphere |
| 11 | 1.8603 | 0.005 | 1.56732 / 42.8 | element 6, asphere |
| 12 | 1.8603 | 2.7324 | 1.56873 / 63.2 | element 7, asphere |
| 13 | -3.3597 | 1.3685 | air | asphere |
| 14 | infinity | 0.7 | 1.5168 / 64.2 |  |
| 15 | infinity | 0.125 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 3 | -3.4222 | -8.7026E-03 | 6.50032E-04 | -1.82231E-05 | 2.13793E-07 | 0 | 0 |
| 4 | -1.48197 | 1.04214E-02 | 9.28244E-03 | -6.82764E-03 | 1.86458E-03 | -2.37484E-04 | 1.25574E-05 |
| 5 | -0.894273 | -2.20233E-02 | -3.70028E-03 | 1.36952E-03 | 2.79431E-05 | -1.34352E-05 | 3.55677E-23 |
| 6 | -1.97883 | -1.48007E-02 | 1.02666E-03 | -4.69596E-06 | 8.27187E-07 | 2.89897E-06 | 3.55677E-23 |
| 10 | -252.57 | 1.2102E-02 | -1.81396E-02 | 5.99112E-03 | -6.96286E-04 | -1.53803E-05 | 3.55677E-23 |
| 11 | -0.570606 | 1.24132E-01 | -8.12986E-02 | 2.27015E-02 | -2.66692E-03 | 5.60579E-05 | 3.55677E-23 |
| 12 | -0.570606 | 1.24132E-01 | -8.12986E-02 | 2.27015E-02 | -2.66692E-03 | 5.60579E-05 | 3.55677E-23 |
| 13 | -16.877 | -2.92075E-02 | 7.37949E-03 | -1.02103E-03 | 6.71278E-05 | 1.31685E-20 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.2175 | mm | 0.006 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- A14 of surface 3: the file had the value of surface 4. The patent prints 0.
