# Miniature camera lens, 5 elements, 3.71 mm, f/2.4

- lens: US9036275B2/example-9
- source: US9036275B2
- example: Example 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.71
- f_number: 2.4
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KONICA MINOLTA, INC. from the patent "Image optical system, imaging
device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.71
mm at f/2.4.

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
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.11 | air | stop |
| 2 | 1.417 | 0.61 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -35.43 | 0.05 | air | asphere |
| 4 | -28.722 | 0.27 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 3.392 | 0.38 | air | asphere |
| 6 | 3.767 | 0.32 | 1.6347 / 23.9 | element 3, asphere |
| 7 | 3.517 | 0.39 | air | asphere |
| 8 | -10.152 | 0.69 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.053 | 0.24 | air | asphere |
| 10 | -1.549 | 0.45 | 1.5305 / 55.7 | element 5, asphere |
| 11 | 2.28 | 0.26 | air | asphere |
| 12 | infinity | 0.25 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.397257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.24817 | -7.4772E-03 | -1.3529E-02 | -5.7476E-02 | 2.3789E-02 | 1.4248E-02 | -1.3426E-01 |
| 3 | 30 | -3.1234E-02 | -9.1389E-02 | 4.5309E-02 | -6.3182E-02 | -6.8757E-02 | 6.2023E-02 |
| 4 | -30 | 4.0655E-02 | 7.1909E-02 | -1.2072E-01 | 5.0445E-02 | 1.0934E-01 | -4.0829E-02 |
| 5 | -8.1961 | 9.7525E-02 | 1.0268E-01 | -2.5257E-03 | -2.0555E-02 | 1.7001E-02 | 1.2224E-01 |
| 6 | -5.6859 | -1.8443E-01 | 2.6593E-02 | -5.4674E-04 | -3.4613E-02 | 7.1971E-02 | -7.177E-02 |
| 7 | -29.555 | -7.4031E-02 | -4.1076E-02 | 1.4762E-02 | 1.6503E-02 | 1.5105E-03 | -3.8687E-03 |
| 8 | 28.962 | -1.8975E-02 | 3.6966E-02 | -3.8773E-02 | -2.5399E-03 | 1.112E-02 | -2.3734E-03 |
| 9 | -2.7231 | 1.4649E-03 | 5.6088E-02 | -2.2148E-02 | -9.3069E-04 | 1.4327E-03 | -1.2286E-04 |
| 10 | -5.5672 | -5.4516E-02 | 1.8814E-02 | 3.6267E-04 | -4.2331E-04 | -7.0943E-06 | 5.3946E-06 |
| 11 | -13.816 | -6.4542E-02 | 1.862E-02 | -4.396E-03 | 3.9423E-04 | -1.2358E-05 | 1.4789E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.71 | mm | 0.0148 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Image height 2.855 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
