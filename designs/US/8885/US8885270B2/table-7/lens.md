# Miniature camera lens, 4 elements, 4.09 mm, f/2.4

- lens: US8885270B2/table-7
- source: US8885270B2
- example: TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.09
- f_number: 2.4
- half_field_deg: 34.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Imaging lens
system, imaging optical device, and digital appliance". It has 4 elements and 8 aspheric surfaces.
The focal length is 4.09 mm at f/2.4, with a half field of 34.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number 2.4 (focal length divided by entrance pupil diameter).
- Half field: 34.5 degrees.
- Image: surface 12, plane.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.032 | air | stop |
| 2 | 1.951 | 0.566 | 1.54470 / 56.2 | element 1, asphere |
| 3 | -17.056 | 0.05 | air | asphere |
| 4 | 2.894 | 0.254 | 1.63200 / 23.4 | element 2, asphere |
| 5 | 1.455 | 1.065 | air | asphere |
| 6 | -120.951 | 0.902 | 1.54470 / 56.2 | element 3, asphere |
| 7 | -2.489 | 0.51 | air | asphere |
| 8 | 1.852 | 0.547 | 1.54470 / 56.2 | element 4, asphere |
| 9 | 1.027 | 0.7 | air | asphere |
| 10 | infinity | 0.145 | 1.51630 / 64.1 | filter or cover glass |
| 11 | infinity | 0.353631 | air |  |
| 12 | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.37954 | 4.2487E-04 | -5.8565E-03 | 2.9946E-03 | 4.004E-03 | 0 | 0 | 0 |
| 3 | 50 | 3.681E-02 | -6.8088E-02 | 9.9686E-02 | -3.0795E-02 | 0 | 0 | 0 |
| 4 | -9.8054 | -3.8873E-02 | -4.1122E-02 | 7.9571E-02 | 7.1123E-03 | -2.3859E-02 | 0 | 0 |
| 5 | -2.7418 | -2.1715E-02 | 2.7806E-02 | -1.6153E-02 | 4.8907E-02 | -2.5155E-02 | 0 | 0 |
| 6 | 5512.9 | 8.8868E-03 | -1.3257E-02 | 1.1592E-02 | -4.1505E-03 | 4.241E-04 | 0 | 0 |
| 7 | -5.4244 | -7.785E-02 | 5.6741E-02 | -3.5018E-02 | 1.6195E-02 | -3.3737E-03 | 3.8167E-05 | 4.7113E-05 |
| 8 | -10.923 | -1.5245E-01 | 3.8133E-02 | -2.9435E-03 | 4.4349E-04 | -2.0516E-04 | 2.2549E-05 | 0 |
| 9 | -4.2062 | -8.0572E-02 | 2.5434E-02 | -6.7765E-03 | 1.2331E-03 | -1.2285E-04 | 4.8562E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.09 | mm | 0.0164 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The table gives no distance from the cover glass to the image. The 2.47 in its last row is the
  effective radius of that surface. The image plane is where the rays on the axis meet.
