# Miniature camera lens, 6 elements, 4.06 mm, f/2.05

- lens: US9810880B2/embodiment-2
- source: US9810880B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.06
- f_number: 2.05
- half_field_deg: 38
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.06 mm at f/2.05, with a half field of 38 degrees.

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
- Half field: 38.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.339 | air | stop |
| 2 | 1.568 | 0.577 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.583 | 0.12 | air | asphere |
| 4 | -86.231 | 0.25 | 1.661 / 20.4 | element 2, asphere |
| 5 | 4.733 | 0.284 | air | asphere |
| 6 | 3.985 | 0.359 | 1.544 / 55.9 | element 3, asphere |
| 7 | 4.91 | 0.15 | air | asphere |
| 8 | 3.134 | 0.24 | 1.584 / 28.2 | element 4, asphere |
| 9 | 3.162 | 0.403 | air | asphere |
| 10 | 19.192 | 0.588 | 1.544 / 55.9 | element 5, asphere |
| 11 | -2.004 | 0.476 | air | asphere |
| 12 | -4.506 | 0.4 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.882 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.313 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.64312 | -2.85E-02 | 2.8033E-02 | -8.2725E-02 | 4.833E-02 | 1.2865E-02 | -3.3418E-02 | 0 |
| 3 | -11.897 | -5.2257E-02 | 2.0897E-02 | 5.809E-02 | -1.6367E-01 | 1.2721E-01 | -3.8886E-02 | 0 |
| 4 | 90 | -1.0242E-01 | 1.9801E-01 | -1.357E-01 | 6.7405E-03 | 5.1443E-02 | -1.2E-02 | 0 |
| 5 | -36.166 | -2.7257E-02 | 1.3997E-01 | -2.3695E-02 | -1.2324E-01 | 1.5274E-01 | -2.1958E-02 | 0 |
| 6 | -50 | -1.6246E-02 | -6.7856E-02 | -9.8264E-02 | 1.9542E-01 | -2.6435E-01 | 1.3853E-01 | 0 |
| 7 | -62.206 | -1.4485E-01 | 2.0552E-01 | -3.2463E-01 | 1.3119E-01 | 1.8951E-02 | -1.863E-02 | 0 |
| 8 | -44.557 | -2.7522E-01 | 1.9553E-01 | 5.8298E-02 | -2.093E-01 | 1.3873E-01 | -1.6209E-02 | -1.1271E-02 |
| 9 | -6.5964 | -3.321E-01 | 2.3408E-01 | -5.6442E-02 | -5.7302E-02 | 1.1315E-01 | -7.1898E-02 | 1.5056E-02 |
| 10 | -1.0602 | -2.4597E-02 | -7.7724E-02 | 3.5887E-02 | -2.757E-02 | 2.9317E-02 | -1.5471E-02 | 2.8451E-03 |
| 11 | -13.879 | -1.2564E-01 | 1.5038E-01 | -1.7464E-01 | 1.0839E-01 | -3.4301E-02 | 5.4967E-03 | -3.6967E-04 |
| 12 | -37.898 | -3.3129E-01 | 2.4915E-01 | -1.4999E-01 | 6.5012E-02 | -1.6383E-02 | 2.1317E-03 | -1.1142E-04 |
| 13 | -15.419 | -1.2373E-01 | 6.5362E-02 | -2.4828E-02 | 6.0096E-03 | -8.8882E-04 | 7.1246E-05 | -2.315E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.06 | mm | 0.0162 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.51 | mm | 0.0281 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.78 | mm | 0.0542 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 34.19 | mm | 0.274 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 145.18 | mm | 1.16 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.37 | mm | 0.027 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.39 | mm | 0.0191 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
