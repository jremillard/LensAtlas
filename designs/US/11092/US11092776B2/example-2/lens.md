# Wide-angle lens, 5 elements, 0.87 mm, f/2

- lens: US11092776B2/example-2
- source: US11092776B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 0.87
- f_number: 2
- half_field_deg: 102.5
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 8
aspheric surfaces. The focal length is 0.87 mm at f/2, with a half field of 102.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 102.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 14.0329 | 1 | 1.743 / 49.22 | element 1 |
| 3 | 3.4793 | 2.146 | air |  |
| 4 | 18.1956 | 0.8037 | 1.544 / 55.86 | element 2, asphere |
| 5 | 1.8 | 1.4041 | air | asphere |
| 6 | -9.149 | 0.9987 | 1.661 / 20.37 | element 3, asphere |
| 7 | -3.37 | 1.3063 | air | asphere |
| 8 | infinity | 0.8339 | air | stop |
| 9 | 3.0577 | 1.4887 | 1.697 / 55.46 | element 4, asphere |
| 10 | -0.9678 | 0.05 | air | asphere |
| 11 | -0.7909 | 0.4 | 1.661 / 20.37 | element 5, asphere |
| 12 | -1.7736 | 0.3491 | air | asphere |
| 13 | infinity | 0.61 | 1.517 / 64.17 |  |
| 14 | infinity | 1.268 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 4 | 0 | 4.794071E-02 | -1.239915E-02 | 1.121893E-03 | -3.727015E-05 | 0 |
| 5 | -6.400111 | 1.936259E-01 | -5.540075E-02 | 4.173892E-03 | 0 | 0 |
| 6 | 0 | 2.651053E-02 | -1.975522E-04 | -6.71517E-04 | 0 | 0 |
| 7 | 0 | 3.293261E-02 | -7.244497E-03 | 1.389994E-03 | 0 | 0 |
| 9 | 0 | 5.650915E-03 | -3.347736E-02 | 1.671009E-02 | -8.54331E-03 | 0 |
| 10 | -0.7616447 | 1.282899E-01 | 4.6675E-04 | -1.137488E-02 | 3.729226E-03 | -4.077999E-04 |
| 11 | -0.9426743 | 2.620588E-01 | -7.448148E-02 | 2.384125E-02 | -4.13521E-03 | 0 |
| 12 | 0 | 1.657169E-01 | -4.543016E-02 | 3.37563E-02 | -1.219801E-02 | 1.537473E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.87 | mm | 0.006 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Image height 1.85 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
