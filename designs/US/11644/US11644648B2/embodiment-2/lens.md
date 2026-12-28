# Wide-angle lens, 6 elements, 3.141 mm, f/2.4

- lens: US11644648B2/embodiment-2
- source: US11644648B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.141
- f_number: 2.4
- half_field_deg: 45.77
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC OPTICS SOLUTIONS PTE. LTD. from the patent "Camera optical lens including
six lenses of ++−+−+ refractive powers". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.141 mm at f/2.4, with a half field of 45.77 degrees.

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
- Half field: 45.765 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.018 | air | stop in the patent, stop |
| 2 | 3.65 | 0.363 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 5.416 | 0.072 | air | 2 in the patent, asphere |
| 4 | -7.002 | 0.294 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | -2.122 | 0.12 | air | 4 in the patent, asphere |
| 6 | 2.978 | 0.262 | 1.6613 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | 2.622 | 0.433 | air | 6 in the patent, asphere |
| 8 | -3.959 | 0.514 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.879 | 0.335 | air | 8 in the patent, asphere |
| 10 | -0.703 | 0.235 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -0.885 | 0.03 | air | 10 in the patent, asphere |
| 12 | 0.953 | 0.574 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 0.837 | 1.153 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 5.3751 | -1.2698E-01 | 5.3503E-01 | -9.2849E+00 | 6.1279E+01 | -2.0537E+02 | 3.4176E+02 | -2.2419E+02 |
| 3 | -9.2303 | -1.4641E-01 | 7.2541E-01 | -5.4579E+00 | 1.5801E+01 | -1.5046E+01 | -6.2339E+00 | 8.7725E+00 |
| 4 | 49.159 | 4.9407E-02 | 2.9214E-01 | -2.384E+00 | 7.1944E+00 | -5.8851E+00 | -9.506E-01 | -4.0497E+00 |
| 5 | 0.94152 | -6.0832E-02 | 3.7152E-01 | -1.0367E+00 | 1.4093E+00 | 1.9638E+00 | -6.2838E+00 | 3.5174E+00 |
| 6 | -52.538 | -1.0334E-01 | -1.5387E-01 | -5.3835E-02 | 3.7034E-01 | -3.1348E-01 | -3.5765E-01 | 5.224E-01 |
| 7 | -26.076 | -1.078E-01 | -1.211E-01 | 5.3845E-03 | 6.0331E-02 | -3.9847E-02 | -5.7741E-02 | 7.9301E-02 |
| 8 | -11.774 | -7.803E-02 | 3.6367E-02 | -3.5601E-03 | -3.1141E-02 | 7.4549E-03 | 6.6497E-02 | -3.9034E-02 |
| 9 | 1.1062 | -8.0222E-02 | 5.1701E-02 | 1.422E-02 | 6.0209E-03 | 1.0851E-02 | 2.6841E-03 | -5.528E-03 |
| 10 | -3.9921 | -3.1915E-02 | -4.086E-03 | 1.318E-02 | -2.9833E-03 | -5.7343E-03 | -1.9303E-03 | 9.7896E-04 |
| 11 | -3.364 | 5.5752E-02 | -1.3179E-02 | -2.2921E-03 | -3.2554E-04 | -2.3916E-06 | 8.7918E-05 | 8.4018E-05 |
| 12 | -4.1124 | -5.4108E-02 | 3.7044E-03 | 2.1833E-04 | 3.4868E-05 | -1.2578E-06 | -1.6673E-06 | -2.7547E-07 |
| 13 | -3.2285 | -4.343E-02 | 7.3954E-03 | -8.666E-04 | 3.4152E-05 | 1.89E-06 | 7.8688E-08 | -4.2247E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.141 | mm | 0.0126 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.765 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
