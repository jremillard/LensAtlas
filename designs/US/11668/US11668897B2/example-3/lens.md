# Miniature camera lens, 5 elements, 7.21 mm, f/2.4

- lens: US11668897B2/example-3
- source: US11668897B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.21
- f_number: 2.4
- half_field_deg: 14.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 5
elements and 10 aspheric surfaces. The focal length is 7.21 mm at f/2.4, with a half field of 14.7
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
- Half field: 14.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8276 | air | stop |
| 2 | 1.5674 | 1.1966 | 1.544 / 55.93 | element 1, asphere |
| 3 | -26.4128 | 0.1811 | air | asphere |
| 4 | 9.1794 | 0.23 | 1.671 / 19.24 | element 2, asphere |
| 5 | 2.3459 | 0.3935 | air | asphere |
| 6 | infinity | 0.0776 | air |  |
| 7 | -14.0053 | 0.2578 | 1.544 / 55.93 | element 3, asphere |
| 8 | 3.6143 | 1.7823 | air | asphere |
| 9 | -4.2089 | 0.6018 | 1.671 / 19.24 | element 4, asphere |
| 10 | -2.0295 | 0.0534 | air | asphere |
| 11 | -1.6349 | 0.39 | 1.544 / 55.93 | element 5, asphere |
| 12 | -3.2593 | 0.3 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.17 |  |
| 14 | infinity | 0.4257 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3457682 | -2.424729E-03 | 4.441366E-02 | -8.89479E-02 | 1.044394E-01 | -6.800165E-02 | 2.294748E-02 | -3.124037E-03 |
| 3 | 1.138584 | -3.269026E-02 | 7.47158E-02 | -5.254751E-02 | -6.289692E-03 | 3.391525E-02 | -1.913125E-02 | 3.417252E-03 |
| 4 | 62.04916 | -1.479395E-01 | 3.004874E-01 | -7.747315E-02 | -3.735328E-01 | 5.8702E-01 | -3.579566E-01 | 7.734337E-02 |
| 5 | -37.5177 | 2.495935E-01 | -3.450946E-01 | 1.333171E+00 | -1.836224E+00 | 1.278514E+00 | 0 | 0 |
| 7 | -69.43341 | 2.30082E-01 | -6.454443E-01 | 3.384087E+00 | -1.00032E+01 | 1.705452E+01 | -1.528295E+01 | 5.60439E+00 |
| 8 | 8.880131 | 2.127847E-01 | -1.238251E-01 | 4.675215E-01 | -1.909197E+00 | 4.181211E+00 | -4.640212E+00 | 2.060422E+00 |
| 9 | -24.64807 | -6.632187E-02 | 6.736174E-02 | -4.556941E-02 | 6.46159E-04 | 8.889459E-03 | -2.497369E-03 | 1.508E-04 |
| 10 | -1.456021 | -7.445058E-02 | 1.391439E-01 | -1.224123E-01 | 5.134551E-02 | -1.217252E-02 | 2.052155E-03 | -2.038227E-04 |
| 11 | -1.675785 | -2.538797E-02 | 6.850965E-02 | -6.222485E-02 | 3.621415E-02 | -1.192001E-02 | 2.060674E-03 | -1.478328E-04 |
| 12 | 0.5702291 | 3.086805E-02 | -6.564286E-02 | 5.470544E-02 | -1.889906E-02 | 2.361557E-03 | 9.327246E-05 | -3.120806E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.21 | mm | 0.0288 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.7 deg | 2.04 | mm | 0.0408 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `ih` (calculated 1.90873): the printed height may be that of the image sensor,
  or a rounded field angle.
