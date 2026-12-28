# Miniature camera lens, 4 elements, 4.943 mm, f/2.69

- lens: US7889441B2/table-9
- source: US7889441B2
- example: Table 9, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.943
- f_number: 2.69
- half_field_deg: 36.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Techwin Co., Ltd. from the patent "Lens system". It has 4
elements and 7 aspheric surfaces. The focal length is 4.943 mm at f/2.69, with a half field of 36.2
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
- Half field: 36.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.0915 | 1.32 | 1.6935 / 53.2 | element 1, stop, asphere |
| 2 | -3.3684 | 0.1963 | air | asphere |
| 3 | -17.5255 | 0.7196 | 1.73688 / 26.7 | element 2 |
| 4 | 3.4541 | 0.4965 | air | asphere |
| 5 | 1959.24 | 1.4895 | 1.54353 / 56.2 | element 3, asphere |
| 6 | -2.0132 | 0.5224 | air | asphere |
| 7 | -1111.2229 | 0.7349 | 1.54353 / 56.2 | element 4, asphere |
| 8 | 1.8741 | 0.3 | air | asphere |
| 9 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 10 | infinity | 0.7119 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -0.7995 | -1.49322E-02 | -5.00245E-03 | -8.61103E-04 | -8.55355E-04 | 0 |
| 2 | 1.1685 | -3.83857E-04 | -2.56597E-03 | -1.65914E-03 | 0 | 0 |
| 4 | 0 | -2.98774E-03 | 3.90412E-04 | 0 | 0 | 0 |
| 5 | -7856527.4 | 7.90925E-03 | -1.07356E-02 | 6.471E-03 | -1.16744E-03 | 0 |
| 6 | -7.27 | -6.73281E-02 | 3.74893E-02 | -1.7493E-02 | 4.94359E-03 | -4.87358E-04 |
| 7 | -2154503.9 | -6.81047E-02 | 4.09038E-03 | 1.72016E-03 | -1.76728E-04 | 0 |
| 8 | -4.4142 | -4.42903E-02 | 8.47493E-03 | -1.28566E-03 | 1.02141E-04 | -3.24247E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.943 | mm | 0.0198 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
