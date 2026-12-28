# Miniature camera lens, 5 elements, 5.86 mm, f/2.6

- lens: US11726300B2/example-2
- source: US11726300B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.86
- f_number: 2.6
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 5.86 mm at f/2.6, with a half field of 24
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 24.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.4509 | 0.8736 | 1.544 / 55.93 | element 1, asphere |
| 2 | -16.7474 | 0.03 | air | asphere |
| 3 | 4.2508 | 0.24 | 1.661 / 20.37 | element 2, asphere |
| 4 | 1.7886 | 0.2226 | air | asphere |
| 5 | infinity | 0.1021 | air | stop in the patent, stop |
| 6 | -13.2075 | 0.26 | 1.535 / 55.69 | element 3, asphere |
| 7 | 7.0841 | 1.4449 | air | asphere |
| 8 | -6.991 | 0.6311 | 1.671 / 19.24 | element 4, asphere |
| 9 | -3.9021 | 0.1959 | air | asphere |
| 10 | -2.9179 | 0.4149 | 1.535 / 55.69 | element 5, asphere |
| 11 | infinity | 0.575 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.1002 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.1653765 | -5.825023E-03 | -2.908529E-03 | -6.649254E-03 | 1.835901E-03 | -1.657114E-03 | 1.620813E-03 | -8.679154E-04 |
| 2 | 0 | 2.863207E-02 | 1.628884E-03 | 2.55863E-02 | -1.609026E-02 | -1.412828E-02 | 1.28466E-02 | -1.342835E-03 |
| 3 | 0 | -7.328383E-02 | 1.561475E-01 | -1.942164E-01 | 5.553624E-01 | -9.555361E-01 | 7.378946E-01 | -2.166766E-01 |
| 4 | -1.936409 | -3.031466E-02 | 4.521889E-01 | -1.907027E+00 | 7.875217E+00 | -1.684723E+01 | 1.828901E+01 | -8.119346E+00 |
| 6 | 0 | 1.871475E-01 | -3.589476E-01 | 3.10942E+00 | -1.317657E+01 | 2.989366E+01 | -3.472133E+01 | 1.594615E+01 |
| 7 | 0 | 1.644761E-01 | 4.76177E-01 | -2.403781E+00 | 6.490712E+00 | -9.698853E+00 | 7.1E+00 | -2E+00 |
| 8 | 0 | 2.871126E-02 | -1.882317E-01 | 2.934166E-01 | -2.497614E-01 | 1.157075E-01 | -2.533E-02 | -8.227054E-06 |
| 9 | 0 | 2.948014E-02 | -1.739812E-01 | 2.627345E-01 | -2.183721E-01 | 1.085475E-01 | -3.287407E-02 | 5.839352E-03 |
| 10 | 0.1409764 | -2.677537E-01 | 5.258554E-01 | -5.502525E-01 | 3.528743E-01 | -1.430033E-01 | 3.692509E-02 | -5.90208E-03 |
| 11 | 0 | -3.379741E-01 | 5.449252E-01 | -4.992399E-01 | 2.801458E-01 | -1.007212E-01 | 2.337357E-02 | -3.395015E-03 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 1.074584E-03 | -1.440677E-04 |
| 9 | -5.380203E-04 | 1.827723E-05 |
| 10 | 5.33203E-04 | -2.085291E-05 |
| 11 | 2.811402E-04 | -1.013249E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.86 | mm | 0.0234 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 24.0 deg | 2.65 | mm | 0.053 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
