# Wide-angle lens, 6 elements, 0.95 mm, f/2

- lens: US10795123B2/embodiment-4
- source: US10795123B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.95
- f_number: 2
- half_field_deg: 75.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens assembly,
image capturing unit and electronic device". It has 6 elements and 8 aspheric surfaces. The focal
length is 0.95 mm at f/2, with a half field of 75.2 degrees.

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
- Half field: 75.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.239 | 1.303 | 1.639 / 55.4 | element 1 |
| 2 | 5.256 | 1.887 | air |  |
| 3 | -6.634 | 1.686 | 1.544 / 55.9 | element 2, asphere |
| 4 | 3.266 | 2.546 | air | asphere |
| 5 | 15.608 | 2.47 | 1.639 / 23.3 | element 3, asphere |
| 6 | -7.375 | 1.888 | air | asphere |
| 7 | infinity | 0.341 | air | stop |
| 8 | 3.929 | 2.305 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.507 | 0.04 | 1.485 / 53.2 | element 5, asphere |
| 10 | -0.518 | 0.611 | 1.639 / 23.5 | element 6, asphere |
| 11 | -1.45 | 1.2 | air | asphere |
| 12 | infinity | 0.7 | 1.517 / 64.2 |  |
| 13 | infinity | 0.806 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -80.771 | 1.1521E-02 | -7.8122E-04 | 4.0106E-05 | -1.3892E-06 | 1.7547E-08 |
| 4 | -0.95353 | 2.3017E-02 | -2.0463E-04 | -4.4213E-04 | 3.6104E-05 | -8.2554E-07 |
| 5 | -38.476 | -3.0672E-03 | 2.6031E-04 | -1.4023E-05 | 1.0161E-06 | 0 |
| 6 | -1.7067 | 1.2486E-03 | -2.2357E-04 | 6.7902E-05 | -2.7438E-06 | 0 |
| 8 | 1.7021 | -4.2072E-03 | -6.1316E-03 | 3.9294E-03 | -2.7576E-04 | 0 |
| 9 | -0.88067 | 3.4126E-02 | 2.3548E-01 | -3.1997E-02 | -5.0366E-02 | 2.5476E-02 |
| 10 | -0.97856 | -7.6505E-02 | 1.7781E-01 | -2.1242E-02 | -2.9452E-02 | 9.3746E-03 |
| 11 | -1.1771 | 1.6598E-02 | 7.6848E-03 | -2.5779E-03 | 2.5543E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.95 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.74 | mm | 0.0779 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.8 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.18 | mm | 0.0654 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.01 | mm | 0.00808 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
