# Miniature camera lens, 5 elements, 3.7 mm, f/2

- lens: US12222581B2/example-1
- source: US12222581B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.7
- f_number: 2
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS Co., Ltd. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.7 mm at f/2, with a half field of 39.3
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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3588 | air | stop |
| 2 | 1.2203 | 0.6097 | 1.535 / 55.69 | element 1, asphere |
| 3 | 5.5663 | 0.0537 | air | asphere |
| 4 | 12.166 | 0.2 | 1.661 / 20.37 | element 2, asphere |
| 5 | 3.4733 | 0.3097 | air | asphere |
| 6 | -28.6625 | 0.4 | 1.614 / 25.59 | element 3, asphere |
| 7 | -31.3208 | 0.4265 | air | asphere |
| 8 | -7.8507 | 0.5146 | 1.535 / 55.69 | element 4, asphere |
| 9 | -1.3706 | 0.1753 | air | asphere |
| 10 | -7.1976 | 0.5127 | 1.535 / 55.69 | element 5, asphere |
| 11 | 1.3952 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.2838 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.6442009 | 1.998263E-02 | 2.042566E-01 | -7.227408E-01 | 1.60352E+00 | -2.03553E+00 | 1.380844E+00 | -4.538982E-01 |
| 3 | 0 | -6.092753E-02 | -1.137059E+00 | 6.458684E+00 | -1.687084E+01 | 2.391524E+01 | -1.792066E+01 | 5.544517E+00 |
| 4 | 0 | -7.647532E-02 | -8.891448E-01 | 6.960006E+00 | -1.995914E+01 | 3.045298E+01 | -2.425421E+01 | 8.047653E+00 |
| 5 | 8.019344 | 8.385006E-03 | -3.166782E-01 | 4.001527E+00 | -1.334958E+01 | 2.41779E+01 | -2.282176E+01 | 9.70217E+00 |
| 6 | 0 | -1.777942E-01 | -1.649236E-01 | 7.290064E-01 | -2.078353E+00 | 3.428064E+00 | -3.268401E+00 | 1.371069E+00 |
| 7 | 0 | -1.472273E-01 | 1.289102E-01 | -6.545542E-01 | 1.657575E+00 | -2.219747E+00 | 1.561463E+00 | -4.330539E-01 |
| 8 | 0 | 7.623529E-02 | -3.659808E-01 | 6.318437E-01 | -8.232734E-01 | 7.393829E-01 | -4.593076E-01 | 1.959055E-01 |
| 9 | -5.753058 | -5.506982E-02 | -7.944182E-02 | 1.969281E-01 | -2.03092E-01 | 1.608408E-01 | -9.067754E-02 | 3.109594E-02 |
| 10 | 1.312877 | -3.06855E-01 | 1.465386E-01 | 5.435976E-02 | -7.353972E-02 | 3.094931E-02 | -7.069209E-03 | 9.387802E-04 |
| 11 | -8.511152 | -1.868552E-01 | 1.469933E-01 | -8.930352E-02 | 3.910967E-02 | -1.207762E-02 | 2.509478E-03 | -3.314435E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | -5.032627E-02 | 5.63546E-03 |
| 9 | -5.690775E-03 | 4.250815E-04 |
| 10 | -6.835416E-05 | 2.108956E-06 |
| 11 | 2.525655E-05 | -8.512804E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.7 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 39.3 deg | 3.07 | mm | 0.0614 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
