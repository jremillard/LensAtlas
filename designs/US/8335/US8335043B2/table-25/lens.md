# Miniature camera lens, 6 elements, 6.48 mm, f/2.83

- lens: US8335043B2/table-25
- source: US8335043B2
- example: Table 25, TABLE-US-00025 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.48
- f_number: 2.83
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co. from the patent "Image taking optical system". It
has 6 elements and 10 aspheric surfaces. The focal length is 6.48 mm at f/2.83, with a half field of
39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.372896 | 1.45 | 1.53 / 55.8 | element 1, asphere |
| 2 | 1.863485 | 1.035 | air | asphere |
| 3 | 36.566128 | 0.646 | 1.614 / 25.6 | element 2, asphere |
| 4 | 13.28184 | 0.199 | air | asphere |
| 5 | 4.949803 | 0.797 | 1.543 / 56.5 | element 3, asphere |
| 6 | -11.680493 | 0.04 | air | asphere |
| 7 | infinity | 0.23 | air | stop |
| 8 | 7.419913 | 1.449 | 1.517 / 64.2 | element 4 |
| 9 | -1.780861 | 0.083 | air |  |
| 10 | -2.94629 | 0.45 | 1.583 / 30.2 | element 5, asphere |
| 11 | 5.369251 | 0.943 | air | asphere |
| 12 | 3.474534 | 0.677 | 1.65 / 21.4 | element 6, asphere |
| 13 | 2.62148 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.4 | air |  |
| 16 | infinity | 0.4 | 1.517 / 64.2 |  |
| 17 | infinity | 0.36 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -4.16031 | 2.0422E-02 | -8.10236E-03 | 9.73522E-04 | -4.40335E-05 |
| 2 | -1.87392 | -2.54079E-04 | -5.23912E-03 | 6.79689E-03 | -1.50181E-03 |
| 3 | 73.2838 | 4.30155E-02 | 3.63783E-03 | -1.15248E-03 | -1.477E-03 |
| 4 | 89.9991 | 4.46201E-02 | 1.09999E-02 | 1.37326E-04 | -6.55166E-03 |
| 5 | 4.3071 | 9.22747E-03 | 3.55915E-02 | -7.16999E-05 | 3.12464E-03 |
| 6 | 64.1233 | 7.14949E-03 | 6.68309E-02 | -5.42278E-02 | 5.22801E-02 |
| 10 | 0.676343 | -1.04681E-01 | 1.74568E-02 | 1.40302E-02 | -3.37468E-03 |
| 11 | -70.7575 | -6.02578E-02 | 8.26398E-03 | 4.6646E-04 | 8.44401E-05 |
| 12 | -88.7968 | -1.86598E-03 | 3.99402E-03 | -2.11209E-03 | 4.14398E-05 |
| 13 | -71.2362 | -5.279E-02 | 2.27806E-02 | -5.19839E-03 | 3.99057E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.48 | mm | 0.0259 | printed | TABLE-US-00025 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1169.16 | mm | 9.35 | printed | TABLE-US-00025 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -34.32 | mm | 0.275 | printed | TABLE-US-00025 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.51 | mm | 0.0521 | printed | TABLE-US-00025 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.94 | mm | 0.0235 | printed | TABLE-US-00025 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.2 | mm | 0.051 | printed | TABLE-US-00025 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -23.91 | mm | 0.191 | printed | TABLE-US-00025 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
