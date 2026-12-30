# Miniature camera lens, 6 elements, 4.212 mm, f/2.2

- lens: US9612420B2/embodiment-2
- source: US9612420B2
- example: Embodiment 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.212
- f_number: 2.2
- half_field_deg: 34.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It
has 6 elements and 12 aspheric surfaces. The focal length is 4.212 mm at f/2.2, with a half field of
34.3 degrees.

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
- Half field: 34.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.281 | air | stop |
| 2 | 1.722 | 0.578 | 1.535 / 56.1 | element 1, asphere |
| 3 | -8.86 | 0.03 | air | asphere |
| 4 | 4.043 | 0.25 | 1.636 / 23.9 | element 2, asphere |
| 5 | 1.603 | 0.357 | air | asphere |
| 6 | -9.217 | 0.41 | 1.535 / 56.1 | element 3, asphere |
| 7 | -2.586 | 0.139 | air | asphere |
| 8 | -3.54 | 0.25 | 1.535 / 56.1 | element 4, asphere |
| 9 | -4.179 | 0.293 | air | asphere |
| 10 | -0.852 | 0.322 | 1.535 / 56.1 | element 5, asphere |
| 11 | -1.159 | 0.036 | air | asphere |
| 12 | 2.041 | 1.116 | 1.535 / 56.1 | element 6, asphere |
| 13 | 1.836 | 0.621 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.572 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.034254 | 5.3371E-03 | 1.7663E-02 | -4.1386E-02 | -1.1859E-02 | 9.5259E-02 | -7.3803E-02 | 0 |
| 3 | 0 | -2.5127E-02 | 1.443E-01 | -1.6655E-01 | 1.8052E-02 | 5.289E-02 | -3.7466E-02 | 0 |
| 4 | -89.339 | -7.6628E-02 | 8.5102E-02 | 5.0746E-02 | -1.6719E-01 | 5.6498E-02 | 2.2167E-02 | 0 |
| 5 | -7.3732 | -1.5086E-02 | 2.4174E-03 | 1.6763E-01 | -2.6778E-01 | 1.7043E-01 | -1.848E-02 | 0 |
| 6 | 0 | -1.4228E-03 | -5.1471E-02 | -2.2146E-03 | 6.1843E-02 | -4.3513E-03 | -9.7686E-03 | 0 |
| 7 | -14.241 | -4.1021E-02 | -5.837E-02 | 1.9878E-02 | -8.9884E-03 | 1.4296E-02 | 2.0152E-03 | 0 |
| 8 | 0 | -9.8116E-02 | -1.0081E-01 | 5.5904E-02 | -5.1849E-02 | 3.1942E-02 | 7.2341E-02 | -3.7625E-02 |
| 9 | 2.4427 | -1.0931E-01 | -2.8527E-02 | 2.8361E-02 | 3.5475E-02 | -9.3131E-03 | 4.7973E-04 | 1.0709E-03 |
| 10 | -5.0427 | -4.9546E-02 | -2.5777E-03 | 1.0003E-01 | -5.1399E-02 | -1.9461E-03 | 5.0424E-03 | -1.2073E-03 |
| 11 | -0.78304 | 1.293E-01 | -4.1565E-02 | 2.9985E-02 | 9.8155E-03 | -4.6056E-03 | -3.7856E-03 | 1.2126E-03 |
| 12 | -24.979 | -1.5475E-01 | 9.3654E-02 | -6.5798E-02 | 3.8497E-02 | -1.2234E-02 | 1.9044E-03 | -1.158E-04 |
| 13 | -8.4275 | -6.4113E-02 | 2.9272E-02 | -1.3648E-02 | 4.4605E-03 | -9.0768E-04 | 1.0173E-04 | -4.7341E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.212 | mm | 0.0168 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
