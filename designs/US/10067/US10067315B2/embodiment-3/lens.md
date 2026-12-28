# Wide-angle lens, 5 elements, 1.083 mm, f/2.8

- lens: US10067315B2/embodiment-3
- source: US10067315B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.083
- f_number: 2.8
- half_field_deg: 104.55
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by SINTAI OPTICAL (SHENZHEN) CO., LTD. from the patent "Lens assembly". It has 5
elements and 8 aspheric surfaces. The focal length is 1.083 mm at f/2.8, with a half field of 104.55
degrees.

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
- Half field: 104.55 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 15.145 | 1.216 | 1.583 / 59.4 | element 1 |
| 2 | 3.931 | 2.146 | air |  |
| 3 | -9.998 | 1.128 | 1.535 / 55.7 | element 2, asphere |
| 4 | 1.16 | 0.318 | air | asphere |
| 5 | 1.755 | 1.303 | 1.636 / 23.9 | element 3, asphere |
| 6 | -10.05 | 0.511 | air | asphere |
| 7 | infinity | 0.413 | air | stop |
| 8 | 5.078 | 2.001 | 1.535 / 55.7 | element 4, asphere |
| 9 | -1.024 | 0.1 | air | asphere |
| 10 | 2.241 | 0.519 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.36 | 0.529 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.517 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -23.663 | -2.0451E-04 | -1.182E-04 | -1.8778E-06 | 3.7222E-06 | -2.1427E-07 |
| 4 | -0.51448 | -6.1321E-02 | -2.0224E-02 | 7.3503E-04 | 2.1153E-04 | -4.0696E-04 |
| 5 | -0.065738 | 4.1613E-03 | -1.3477E-02 | -2.0063E-03 | 1.141E-03 | -1.7308E-04 |
| 6 | -17.714 | 6.97E-02 | -1.01E-01 | 1.249E-01 | -8.0046E-02 | 1.8096E-02 |
| 8 | -59.58 | 1.6688E-02 | 2.0785E-03 | -6.9256E-03 | 1.9944E-03 | -6.2233E-05 |
| 9 | -1.2795 | -9.2826E-03 | 6.3432E-03 | 5.0546E-04 | 2.7226E-04 | -6.2233E-05 |
| 10 | -23.073 | -2.4554E-02 | -3.2399E-03 | -7.2507E-05 | -4.1094E-05 | 7.8409E-05 |
| 11 | -8.3611 | -1.7709E-03 | 1.1321E-03 | -1.5733E-03 | -1.5623E-04 | 6.2233E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.0834 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Image height 2.25 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
