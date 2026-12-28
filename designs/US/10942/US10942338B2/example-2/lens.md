# Wide-angle lens, 5 elements, 1.76 mm, f/2.3

- lens: US10942338B2/example-2
- source: US10942338B2
- example: Example 2, TABLE-US-00002 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.76
- f_number: 2.3
- half_field_deg: 60.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and 10
aspheric surfaces. The focal length is 1.76 mm at f/2.3, with a half field of 60.1 degrees.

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
- Half field: 60.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3148 | 1.535 / 55.66 | element 1, asphere |
| 2 | 1.6542 | 0.4688 | air | asphere |
| 3 | infinity | 0.0011 | air | stop |
| 4 | 4.048 | 0.6778 | 1.544 / 55.86 | element 2, asphere |
| 5 | -1.128 | 0.05 | air | asphere |
| 6 | 2.7971 | 0.23 | 1.661 / 20.37 | element 3, asphere |
| 7 | 1.5654 | 0.2015 | air | asphere |
| 8 | -7.5687 | 0.8643 | 1.535 / 55.66 | element 4, asphere |
| 9 | -0.6959 | 0.2595 | air | asphere |
| 10 | 7.6208 | 0.31 | 1.661 / 20.37 | element 5, asphere |
| 11 | 0.899 | 0.2156 | air | asphere |
| 12 | infinity | 0.11 | 1.517 / 64.2 |  |
| 13 | infinity | 0.6916 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 4.654379E-01 | -3.818411E-01 | 2.270034E-01 | 1.666373E-02 | -7.695727E-02 | 0 | 0 |
| 2 | 0 | 9.214608E-01 | 1.987624E-01 | 8.733486E-01 | -2.371458E+00 | 1.728032E+01 | 0 | 0 |
| 4 | 0 | -4.273832E-02 | 8.005231E-01 | -4.465986E+00 | 7.433833E+00 | 1.77E-14 | 0 | 0 |
| 5 | 0 | 2.126795E-02 | -8.592728E-01 | 2.534736E+00 | -2.872225E+00 | 1.7834E-12 | 0 | 0 |
| 6 | 0 | -3.234927E-01 | -5.946656E-01 | 2.750419E+00 | -6.169858E+00 | 7.708193E+00 | -4.649151E+00 | 0 |
| 7 | 0 | -3.218384E-01 | 9.876335E-02 | 8.165333E-02 | -1.269022E-01 | -8.947142E-04 | 3.8571E-12 | 0 |
| 8 | 0 | 1.037902E-01 | 3.379147E-02 | -9.341161E-03 | -1.246479E-02 | -2.401116E-02 | 5.063288E-02 | -2.125843E-02 |
| 9 | -2.669377 | -5.325785E-02 | -8.471565E-03 | -4.795263E-02 | 1.016441E-01 | 2.429943E-03 | 9.414709E-03 | -1.319167E-02 |
| 10 | 0 | -1.27577E-01 | -8.210974E-02 | 3.659173E-03 | 7.824618E-03 | 3.90524E-03 | 7.661677E-04 | -5.847351E-04 |
| 11 | -6.588652 | -1.27129E-01 | 3.286294E-02 | -1.019513E-02 | 1.882715E-03 | 2.137074E-04 | -1.282882E-04 | 8.277415E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.76 | mm | 0.00704 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 60.1 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
