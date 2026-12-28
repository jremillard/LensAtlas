# Miniature camera lens, 5 elements, 3.57 mm, f/2.41

- lens: US9036275B2/example-6
- source: US9036275B2
- example: Example 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.57
- f_number: 2.41
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KONICA MINOLTA, INC. from the patent "Image optical system, imaging
device, and digital apparatus". It has 5 elements and 10 aspheric surfaces. The focal length is 3.57
mm at f/2.41.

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
| 1 | infinity | -0.06 | air | stop |
| 2 | 1.555 | 0.57 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -7.56 | 0.05 | air | asphere |
| 4 | 1000 | 0.27 | 1.6347 / 23.9 | element 2, asphere |
| 5 | 2.506 | 0.37 | air | asphere |
| 6 | 3.427 | 0.32 | 1.6347 / 23.9 | element 3, asphere |
| 7 | 3.343 | 0.4 | air | asphere |
| 8 | -84.92 | 0.76 | 1.5447 / 56.2 | element 4, asphere |
| 9 | -1.072 | 0.25 | air | asphere |
| 10 | -1.872 | 0.42 | 1.5305 / 55.7 | element 5, asphere |
| 11 | 1.734 | 0.27 | air | asphere |
| 12 | infinity | 0.25 | 1.5163 / 64.1 |  |
| 13 | infinity | 0.377553 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.39938 | -1.2568E-02 | -3.2062E-02 | -4.9203E-02 | -8.6832E-03 | -1.1797E-02 | -7.2092E-02 |
| 3 | -18.775 | -6.4618E-03 | -1.1427E-01 | 4.2607E-02 | -6.9959E-02 | -7.5511E-02 | 1.2356E-01 |
| 4 | -30 | 3.6362E-02 | 9.5812E-02 | -1.7117E-01 | 5.2537E-02 | 1.8428E-01 | -8.3823E-02 |
| 5 | -8.5571 | 8.1278E-02 | 9.5732E-02 | 3.0933E-02 | -6.9323E-02 | -9.1683E-02 | 1.8502E-01 |
| 6 | -8.8698 | -1.7474E-01 | 5.9527E-02 | 1.8891E-02 | -4.812E-02 | 7.2968E-02 | -5.0146E-02 |
| 7 | -30 | -8.3587E-02 | -1.5216E-02 | 1.1033E-02 | 1.8902E-02 | 4.8781E-03 | -7.1767E-03 |
| 8 | 30 | -4.0714E-02 | 4.2493E-02 | -3.6558E-02 | -3.2573E-03 | 1.0522E-02 | -2.2728E-03 |
| 9 | -3.7698 | -2.5817E-02 | 5.8619E-02 | -2.0652E-02 | -8.1155E-04 | 1.4427E-03 | -1.7503E-04 |
| 10 | -8.5287 | -6.0026E-02 | 1.8154E-02 | 3.5971E-04 | -4.0624E-04 | -3.6965E-06 | 4.7691E-06 |
| 11 | -11.337 | -6.0468E-02 | 1.8493E-02 | -4.2647E-03 | 3.8345E-04 | -1.3223E-05 | 9.7759E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.57 | mm | 0.0143 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Image height 2.855 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
