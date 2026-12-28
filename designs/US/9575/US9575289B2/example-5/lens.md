# Miniature camera lens, 5 elements, 4.026 mm, f/2.29

- lens: US9575289B2/example-5
- source: US9575289B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.026
- f_number: 2.29
- half_field_deg: 34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
including the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.026 mm at
f/2.29, with a half field of 34 degrees.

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
- Half field: 34.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.41052 | 0.608 | 1.544 / 55.9 | element 1, asphere |
| 2 | -16.42701 | -0.017 | air | asphere |
| 3 | infinity | 0.166 | air | stop |
| 4 | -10.04807 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 3.40681 | 0.512 | air | asphere |
| 6 | 13.26741 | 0.2 | 1.634 / 23.8 | element 3, asphere |
| 7 | 12.54925 | 0.365 | air | asphere |
| 8 | -3.24669 | 0.745 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.12831 | 0.274 | air | asphere |
| 10 | -4.46022 | 0.715 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.67583 | 0.313 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.302 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -4.713263 | 2.1059987E-01 | -1.6164829E-01 | 1.6358254E-01 | -1.0185979E-01 | 2.0432277E-02 | -1.5076664E-02 | 2.1595518E-03 |
| 2 | -581.4879 | -6.6508881E-03 | 4.0303497E-02 | -1.4957427E-01 | 2.8412403E-01 | -3.2905815E-01 | 1.4162631E-01 | 1.2167173E-02 |
| 4 | -241.6888 | 3.3295115E-02 | 3.5887947E-02 | 1.8839479E-01 | -6.1297055E-01 | 8.4877381E-01 | -3.8448328E-01 | -1.6489199E-02 |
| 5 | -7.273626 | 6.6290687E-02 | 5.4499763E-02 | 1.7218482E-01 | -2.912617E-01 | 2.3773499E-01 | -4.6795744E-02 | 1.6558675E-01 |
| 6 | -947.4281 | -2.6750366E-01 | -1.8277152E-01 | 2.0488593E-01 | -2.6265705E-01 | 1.9532079E-01 | 4.1441729E-03 | 8.3132458E-05 |
| 7 | -633.0939 | -2.0635849E-01 | -9.5711932E-02 | 1.0748005E-01 | -2.601351E-02 | 3.2701336E-02 | -3.7921004E-03 | -4.5643707E-03 |
| 8 | 4.797505 | 1.859463E-02 | 3.4073434E-02 | -1.5173523E-01 | 2.0047444E-01 | -1.0466098E-01 | 1.8965462E-02 | 3.2339593E-04 |
| 9 | -4.033323 | -1.2853708E-01 | 1.1494795E-01 | -9.9336505E-02 | 4.7565049E-02 | -8.2426299E-03 | 1.048562E-04 | -2.6904188E-05 |
| 10 | -9.710388 | -6.0351997E-02 | -6.8819454E-03 | 1.077701E-02 | -1.1149303E-03 | -2.1239538E-04 | 1.5288996E-05 | 2.9798736E-06 |
| 11 | -9.264423 | -6.4273204E-02 | 1.7457938E-02 | -5.8954018E-03 | 1.1760298E-03 | -1.2407935E-04 | 4.4806071E-06 | 1.4233917E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.026 | mm | 0.0161 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.813 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
