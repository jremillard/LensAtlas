# Miniature camera lens, 6 elements, 7.03 mm, f/1.8

- lens: US9753258B2/example-1
- source: US9753258B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.03
- f_number: 1.8
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens composed of seven
optical elements". It has 6 elements and 14 aspheric surfaces. The focal length is 7.03 mm at f/1.8,
with a half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.646 | air | stop |
| 2 | 3.175 | 0.943 | 1.544 / 55.57 | element 1, asphere |
| 3 | -98.729 | 0.109 | air | asphere |
| 4 | infinity | 0.351 | 1.535 / 55.66 | asphere |
| 5 | infinity | 0.022 | air | asphere |
| 6 | 6.603 | 0.289 | 1.639 / 23.25 | element 2, asphere |
| 7 | 3.216 | 0.631 | air | asphere |
| 8 | 19.738 | 1.216 | 1.535 / 55.66 | element 3, asphere |
| 9 | -25.172 | 0.792 | air | asphere |
| 10 | -8.048 | 0.58 | 1.535 / 55.66 | element 4, asphere |
| 11 | -3.251 | 0.03 | air | asphere |
| 12 | -99 | 1.296 | 1.614 / 25.58 | element 5, asphere |
| 13 | 99 | 0.559 | air | asphere |
| 14 | -20.796 | 0.721 | 1.535 / 55.66 | element 6, asphere |
| 15 | 3.511 | 0.34 | air | asphere |
| 16 | infinity | 0.21 | 1.517 / 64.2 |  |
| 17 | infinity | 0.672 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 4.87E-04 | -5.001E-04 | 1.85E-04 | -3.162E-05 | 0 | 0 | 0 |
| 3 | 0 | 2.1E-03 | 2.055E-04 | 1.4E-05 | 0 | 0 | 0 | 0 |
| 4 | 0 | 1.609E-03 | 4.134E-04 | 2.233E-05 | 0 | 0 | 0 | 0 |
| 5 | 0 | 6.019E-04 | 1.645E-03 | -1.097E-03 | 1.287E-04 | 0 | 0 | 0 |
| 6 | 0 | -2.405E-02 | 1.127E-02 | -3.448E-03 | 3.769E-04 | 0 | 0 | 0 |
| 7 | 0 | -2.769E-02 | 1.131E-02 | -2.758E-03 | 3.074E-04 | 0 | 0 | 0 |
| 8 | 0 | -9.204E-03 | -1.415E-03 | 3.679E-04 | -1.296E-04 | 0 | 0 | 0 |
| 9 | 0 | -8.98E-03 | -1.524E-03 | -1.981E-04 | 9.885E-06 | 0 | 0 | 0 |
| 10 | 0 | -6.099E-04 | 1.677E-03 | -2.87E-04 | -5.168E-05 | 0 | 0 | 0 |
| 11 | -0.8012 | -2.727E-04 | 5.831E-03 | -8.697E-04 | 3.187E-05 | 0 | 0 | 0 |
| 12 | 0 | -1.084E-02 | 3.56E-03 | -1.245E-03 | 1.835E-04 | -9.956E-06 | 0 | 0 |
| 13 | 0 | 1.064E-03 | -3.51E-03 | 8.101E-04 | -1.052E-04 | 8.637E-06 | -4.124E-07 | 8.502E-09 |
| 14 | 0 | -2.54E-02 | 1.397E-03 | 3.713E-04 | -5.416E-05 | 2.75E-06 | -5.223E-08 | 1.266E-10 |
| 15 | -6.464 | -2.166E-02 | 3.022E-03 | -2.665E-04 | 1.442E-05 | -4.439E-07 | 5.879E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.03 | mm | 0.0281 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
