# Wide-angle lens, 6 elements, 2.94 mm, f/2.57

- lens: US12782681B2/example-3
- source: US12782681B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.94
- f_number: 2.57
- half_field_deg: 52.81
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system, image pickup apparatus,
and lens apparatus". It has 6 elements and 12 aspheric surfaces. The focal length is 2.94 mm at
f/2.57, with a half field of 52.81 degrees.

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
- Half field: 52.81 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.428 | 0.5 | 1.53504 / 55.7 | element 1, asphere |
| 2 | -6.165 | 0.63 | air | asphere |
| 3 | infinity | 0.15 | air | stop |
| 4 | -7.628 | 1.07 | 1.53504 / 55.7 | element 2, asphere |
| 5 | -1.815 | -0.08 | air | asphere |
| 6 | infinity | 0.18 | air |  |
| 7 | 7.545 | 1.25 | 1.53504 / 55.7 | element 3, asphere |
| 8 | -2.571 | 0.27 | air | asphere |
| 9 | -1.727 | 0.4 | 1.6707 / 19.3 | element 4, asphere |
| 10 | -5.353 | 0.17 | air | asphere |
| 11 | 2.612 | 0.65 | 1.53496 / 55.8 | element 5, asphere |
| 12 | 2.704 | 0.28 | air | asphere |
| 13 | 1.75 | 0.6 | 1.6252 / 25.4 | element 6, asphere |
| 14 | 1.626 | 0.52 | air | asphere |
| 15 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 16 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | -10 | 6.03286E-02 | -1.75332E-02 | 3.69655E-03 | -4.24181E-04 | 2.00824E-05 |
| 2 | 0 | 1.54097E-01 | -3.00773E-02 | -3.29964E-03 | 9.9922E-03 | -1.95079E-03 |
| 4 | 0 | -5.7351E-02 | -1.43112E-02 | -3.70522E-02 | 0 | 0 |
| 5 | 0 | -6.58922E-03 | -2.69578E-02 | 1.03067E-02 | 0 | 0 |
| 7 | 0 | 1.85376E-02 | -2.89351E-02 | 1.98658E-02 | -3.56162E-03 | 0 |
| 8 | 0 | -5.62447E-02 | 3.67543E-02 | -1.44583E-02 | 3.60593E-03 | 0 |
| 9 | 0 | -4.12051E-02 | 1.08458E-01 | -3.95017E-02 | 5.66188E-03 | 0 |
| 10 | 0 | -6.1566E-02 | 6.82598E-02 | -1.82649E-02 | 1.61523E-03 | 0 |
| 11 | 0 | -6.15071E-02 | 5.55664E-03 | -7.48021E-04 | 0 | 0 |
| 12 | 0 | -4.30437E-02 | -1.47047E-03 | -1.26674E-08 | 0 | 0 |
| 13 | -2.66556 | -8.92747E-02 | 9.67091E-03 | -1.97026E-04 | 4.59495E-06 | -1.29352E-06 |
| 14 | -1.212 | -9.83604E-02 | 1.78466E-02 | -1.72373E-03 | 8.43631E-05 | -1.71442E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.94 | mm | 0.0118 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.853 | mm | 0.0628 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.181 | mm | 0.0334 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.745 | mm | 0.03 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.979 | mm | 0.0318 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 41.318 | mm | 0.331 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.25 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 52.81 deg | 3.88 | mm | 0.0776 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `bf` (calculated 1.26353): the printed rows (two-decimal spacings) give a
  paraxial focus slightly different from the printed BF.
- **Doubtful value** `ih` (calculated 2.73203): the printed height is that without distortion.
