# Miniature camera lens, 5 elements, 3 mm, f/2.2

- lens: US9057868B1/embodiment-10
- source: US9057868B1
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3
- f_number: 2.2
- half_field_deg: 43.58
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by GLORY SCIENCE CO., LTD. from the patent "Optical lens system". It has 5
elements and 10 aspheric surfaces. The focal length is 3 mm at f/2.2, with a half field of 43.58
degrees.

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
- Half field: 43.58 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.09 | air | stop |
| 2 | 2.16 | 0.44 | 1.544 / 56.5 | element 1, asphere |
| 3 | -64.63 | 0.2 | air | asphere |
| 4 | 5.35 | 0.23 | 1.642 / 22 | element 2, asphere |
| 5 | 2.38 | 0.11 | air | asphere |
| 6 | -30 | 0.62 | 1.515 / 57 | element 3, asphere |
| 7 | -2.13 | 0.3 | air | asphere |
| 8 | -0.69 | 0.28 | 1.515 / 57 | element 4, asphere |
| 9 | -0.68 | 0.07 | air | asphere |
| 10 | 1.39 | 0.61 | 1.544 / 56.5 | element 5, asphere |
| 11 | 0.85 | 0.45 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -27.785 | 2.8844E-01 | -7.318E-01 | 1.0208E+00 | -8.1059E-01 | -2.9375E-01 | 3.7591E-01 | 0 |
| 3 | 12.955 | -1.658E-01 | 2.7465E-02 | -3.4656E-01 | 3.3711E-01 | 1.4618E-01 | -5.938E-01 | 1.652E-01 |
| 4 | 28.444 | -3.4633E-01 | 9.1484E-03 | 1.2758E-01 | -8.1426E-01 | 1.7274E+00 | -1.1832E+00 | -7.6163E-02 |
| 5 | -14.996 | -9.0571E-02 | 4.4201E-02 | -9.1591E-02 | 7.5314E-02 | -2.0793E-01 | 3.2465E-01 | -1.6182E-01 |
| 6 | -40 | -5.1405E-02 | 1.7686E-01 | -4.4608E-02 | -4.2946E-01 | 2.1613E-01 | 3.4451E-01 | -2.1933E-01 |
| 7 | -1.8732 | -1.4115E-01 | 1.8189E-01 | -2.6436E-01 | 6.9739E-01 | -6.5332E-01 | -1.2702E-01 | 2.296E-01 |
| 8 | -3.2459 | -3.407E-01 | 1.8055E-01 | 3.206E-01 | 4.0533E-02 | -2.459E-01 | -2.748E-01 | 2.3512E-01 |
| 9 | -2.2407 | -2.0436E-01 | 4.4439E-02 | 1.5224E-01 | 2.5166E-02 | -7.5839E-02 | 1.2702E-03 | 1.196E-02 |
| 10 | -0.67155 | -4.1407E-01 | 2.8612E-01 | -1.9439E-01 | 8.2476E-02 | -1.6775E-02 | 1.7984E-04 | 3.1837E-04 |
| 11 | -4.6164 | -8.4559E-02 | 3.2908E-02 | -1.2265E-02 | 2.9146E-03 | -4.0555E-04 | 2.2389E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3 | mm | 0.051 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.86 | mm | 0.0309 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.91 | mm | 0.0553 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.43 | mm | 0.0354 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.49 | mm | 0.0679 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.66 | mm | 0.0533 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated 8.66186): printed 8.49, calc 8.66; within/near the
  sensitivity of the steep element to the 2-decimal radii.
