# Miniature camera lens, 5 elements, 6.63 mm, f/2.2

- lens: US10488633B2/example-4
- source: US10488633B2
- example: Example 4, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.63
- f_number: 2.2
- half_field_deg: 40.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Nikon Corporation from the patent "Imaging lens and image capturing
device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.63 mm at f/2.2, with a
half field of 40.4 degrees.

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
- Half field: 40.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 3.16128 | 1.2591 | 1.535 / 55.73 | element 1, asphere |
| 3 | -17.4649 | 0.1 | air | asphere |
| 4 | -23.08917 | 0.6 | 1.6397 / 23.52 | element 2, asphere |
| 5 | 8.0386 | 0.39971 | air | asphere |
| 6 | 33.47049 | 1 | 1.535 / 55.73 | element 3, asphere |
| 7 | 415.97983 | 0.59028 | air | asphere |
| 8 | 4.03603 | 1 | 1.535 / 55.73 | element 4, asphere |
| 9 | 4.34293 | 0.99615 | air | asphere |
| 10 | 6.93635 | 1.54225 | 1.535 / 55.73 | element 5, asphere |
| 11 | 4.87208 | 0.957602 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0 | -3.044112E-03 | -6.657011E-04 | -6.384812E-04 | 1.37967E-04 | -5.876162E-05 | 0 |
| 3 | 0 | -8.452881E-03 | -4.126613E-03 | 1.760778E-03 | -5.237809E-04 | 4.403434E-05 | 0 |
| 4 | 0 | 1.612968E-03 | -1.418453E-03 | 1.322713E-03 | -1.535445E-04 | 0 | 0 |
| 5 | 0 | 7.136121E-03 | 2.22526E-03 | -4.906232E-04 | 3.506202E-04 | -3.126885E-05 | 0 |
| 6 | 0 | -1.041022E-02 | 1.341252E-03 | 4.703229E-05 | -2.925072E-04 | 1.040511E-04 | 0 |
| 7 | 36588.098197 | -2.206946E-02 | 4.964707E-03 | -8.798997E-04 | 6.364621E-05 | 5.903525E-06 | 0 |
| 8 | 0 | -2.872039E-02 | 3.52577E-03 | -3.78369E-04 | 6.570503E-06 | 7.701422E-07 | 0 |
| 9 | -0.704637 | -2.186476E-02 | 2.967636E-03 | -2.938684E-04 | 1.738456E-05 | -4.996629E-07 | 4.449369E-09 |
| 10 | 0 | -2.206083E-02 | 9.031426E-04 | 3.013751E-05 | -1.974726E-06 | 9.62357E-09 | 6.835921E-11 |
| 11 | 0 | -1.448008E-02 | 6.947833E-04 | -2.448315E-05 | -5.647896E-08 | 5.275035E-09 | 8.315521E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.63 | mm | 0.0265 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The image is curved: the patent prints a radius of -28.43542 for the image surface.
