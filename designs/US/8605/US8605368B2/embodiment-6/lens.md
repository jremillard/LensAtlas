# Miniature camera lens, 5 elements, 2.31 mm, f/2.45

- lens: US8605368B2/embodiment-6
- source: US8605368B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.31
- f_number: 2.45
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 2.31 mm at f/2.45, with a
half field of 37.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 0.922997 | 0.365 | 1.544 / 55.9 | element 1, asphere |
| 2 | -5.810657 | -0.012 | air | asphere |
| 3 | infinity | 0.074 | air | stop |
| 4 | -1.526391 | 0.189 | 1.64 / 23.3 | element 2, asphere |
| 5 | -35.863714 | 0.123 | air | asphere |
| 6 | 1.640211 | 0.206 | 1.544 / 55.9 | element 3, asphere |
| 7 | 2.433874 | 0.265 | air | asphere |
| 8 | -1.648303 | 0.447 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.631354 | 0.268 | air | asphere |
| 10 | -0.962606 | 0.223 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.825646 | 0.25 | air | asphere |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.198 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -5.32379 | 7.15433E-01 | -1.52508E+00 | 1.28724E+00 | -4.17695E+00 | -1.32247E+01 | 7.518E+00 |
| 2 | -50 | -7.77584E-02 | -4.48204E-01 | -2.99897E+00 | 7.21414E+00 | -1.46516E+01 | 1.65363E+01 |
| 4 | -22.4876 | 2.5823E-01 | 1.71026E+00 | -6.63027E+00 | 2.31563E+00 | 4.87561E+01 | -3.14111E+01 |
| 5 | -50 | 5.75214E-01 | 8.03187E-01 | -1.03658E+00 | -2.17338E+00 | 1.64333E+01 | 4.16906E+00 |
| 6 | -2.27818 | -9.77036E-01 | 6.11452E-02 | 1.09427E+00 | -4.42285E+00 | 1.72965E+00 | -8.46458E+00 |
| 7 | -1 | -4.99005E-01 | -5.67055E-01 | 1.07027E+00 | -1.09107E+00 | 3.39896E+00 | -4.4336E-01 |
| 8 | 4.01294 | 1.56732E-02 | 7.77875E-01 | -2.56143E+00 | 5.33334E+00 | -5.64747E+00 | 4.17734E+00 |
| 9 | -3.26867 | -4.53135E-01 | 9.21776E-01 | -1.14287E+00 | 1.40492E+00 | -7.54039E-01 | -2.80816E-01 |
| 10 | -5.67756 | -3.05516E-01 | -3.55941E-02 | 1.58903E-01 | -1.76595E-01 | -7.21212E-02 | 1.37E-01 |
| 11 | -41.6639 | -2.00179E-01 | 8.81118E-02 | -7.03322E-02 | 2.36231E-02 | -6.56404E-03 | 1.0613E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.31 | mm | 0.00924 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 1.49 | mm | 0.0119 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.47 | mm | 0.0678 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.63 | mm | 0.013 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.13 | mm | 0.00904 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
