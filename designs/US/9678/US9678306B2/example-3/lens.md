# Miniature camera lens, 5 elements, 3.03 mm, f/2.2

- lens: US9678306B2/example-3
- source: US9678306B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.03
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of six optical
elements". It has 5 elements and 12 aspheric surfaces. The focal length is 3.03 mm at f/2.2, with a
half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.155 | air | stop |
| 2 | 1.38 | 0.411 | 1.544 / 55.57 | element 1, asphere |
| 3 | 26.639 | 0.069 | air | asphere |
| 4 | 8.467 | 0.19 | 1.635 / 23.97 | element 2, asphere |
| 5 | 1.828 | 0.168 | air | asphere |
| 6 | 1.69 | 0.242 | 1.535 / 56.16 | element 3, asphere |
| 7 | 2.681 | 0.475 | air | asphere |
| 8 | -1.826 | 0.403 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.666 | 0.065 | air | asphere |
| 10 | 4.555 | 0.369 | 1.535 / 56.16 | element 5, asphere |
| 11 | 0.725 | 0.184 | air | asphere |
| 12 | infinity | 0.195 | 1.535 / 56.16 | asphere |
| 13 | infinity | 0.15 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.444 | -5.443E-02 | 6.972E-02 | -6.672E-01 | 7.618E-01 | 9.297E-01 | -2.958E+00 |
| 3 | 0 | -3.053E-01 | 1.952E+00 | -8.107E+00 | 1.821E+01 | -2.561E+01 | 1.557E+01 |
| 4 | 0 | -5.446E-01 | 3.609E+00 | -1.232E+01 | 2.458E+01 | -3.265E+01 | 2.091E+01 |
| 5 | -21.78 | -1.257E-01 | 1.565E+00 | -4.105E+00 | 5.931E+00 | -6.942E+00 | 4.411E+00 |
| 6 | 0 | -4.726E-01 | 4.54E-01 | -5.755E-01 | 1.126E+00 | -8.412E-01 | 0 |
| 7 | 0 | -1.805E-01 | -2.462E-02 | -2.497E-01 | 5.553E-01 | 0 | 0 |
| 8 | 0 | 1.29E-01 | 3.617E-02 | -1.011E-01 | -1.672E-01 | 1.217E-01 | 0 |
| 9 | -3.94 | -2.073E-01 | 3.303E-01 | -1.691E-01 | 9.536E-02 | -6.336E-02 | 1.149E-02 |
| 10 | 0 | -2.812E-01 | 7.04E-02 | 2.322E-02 | -1.402E-02 | 3.049E-03 | -4.438E-04 |
| 11 | -6.903 | -2.091E-01 | 1.05E-01 | -5.249E-02 | 1.567E-02 | -2.204E-03 | 8.336E-05 |
| 12 | 0 | -1.928E-03 | 1.22E-03 | 1.584E-04 | -1.395E-04 | 0 | 0 |
| 13 | 0 | 1.79E-02 | -3.763E-03 | -1.215E-04 | -4.048E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.03 | mm | 0.0121 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.27 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.959576). The patent means something else, or the number was misread.
