# Camera lens, 7 elements, 14 mm, f/3.1

- lens: US12411318B2/table-13
- source: US12411318B2
- example: Table 13, TABLE-US-00013 in text.md
- type: camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 14
- f_number: 3.1
- half_field_deg: 16.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system". It
has 7 elements and 14 aspheric surfaces. The focal length is 14 mm at f/3.1, with a half field of
16.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 16.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.2 | 1.6349 / 23.9 |  |
| 2 | infinity | 3.2 | 1.6349 / 23.9 |  |
| 3 | infinity | 1.4598 | air |  |
| 4 | 13.29356 | 2.4 | 1.66 / 20.4 | element 1, asphere |
| 5 | 55.35429 | 1.4 | air | asphere |
| 6 | 86.54097 | 1 | 1.5676 / 37.3 | element 2, asphere |
| 7 | 4.62921 | 0 | air | asphere |
| 8 | infinity | 4.99573 | air | stop |
| 9 | 5.09364 | 2.2283 | 1.5441 / 56 | element 3, asphere |
| 10 | -9.581 | 0.25 | air | asphere |
| 11 | -14.1695 | 1.2 | 1.615 / 25.9 | element 4, asphere |
| 12 | 10.17742 | 0.2726 | air | asphere |
| 13 | 8.01012 | 1.2 | 1.5441 / 56 | element 5, asphere |
| 14 | -68.14193 | 4.21427 | air | asphere |
| 15 | -11.48048 | 3.38 | 1.6714 / 19.2 | element 6, asphere |
| 16 | -6.76743 | 0.42 | air | asphere |
| 17 | -25.92795 | 0.673 | 1.5441 / 56 | element 7, asphere |
| 18 | 7.39724 | 3 | air | asphere |
| 19 | infinity | 0.11 | 1.5167 / 64.1 |  |
| 20 | infinity | 0.8062 | air |  |
| 21 | infinity | 0.2398 | air | added in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -17.57401954 | 1.664826E-03 | -5.81E-05 | 3.04E-07 | 1.96E-06 | -5.66E-07 | 8.14E-08 | -6.6E-09 |
| 5 | -99 | 1.577863E-03 | -2.08991E-04 | 5.64E-05 | -9.6E-06 | 9.72E-10 | 2.91E-07 | -5.19E-08 |
| 6 | 0 | -6.970916E-03 | -1.2E-06 | 3.7904E-04 | -1.72E-04 | 4.49E-05 | -7.55E-06 | 8E-07 |
| 7 | 0 | -1.0342467E-02 | 4.63001E-04 | 3.02E-04 | -1.73627E-04 | 5.11E-05 | -9.4E-06 | 1.07E-06 |
| 9 | 0 | -2.33794E-04 | -3.36E-05 | 5.82E-05 | -3.45E-05 | 1.06E-05 | -1.82E-06 | 1.8E-07 |
| 10 | 0 | -5.979013E-03 | 7.667736E-03 | -4.33E-03 | 1.473972E-03 | -3.2E-04 | 4.48E-05 | -3.88E-06 |
| 11 | 0 | -1.2750259E-02 | 1.3729473E-02 | -8.188159E-03 | 3.01475E-03 | -7.15998E-04 | 1.1E-04 | -1.04E-05 |
| 12 | 0 | -1.8939665E-02 | 2.2025044E-02 | -1.4370142E-02 | 5.858933E-03 | -1.541652E-03 | 2.60413E-04 | -2.71E-05 |
| 13 | 0 | -1.3292598E-02 | 1.8002103E-02 | -1.1696733E-02 | 4.701092E-03 | -1.208219E-03 | 1.98292E-04 | -2E-05 |
| 14 | 0 | 1.349832E-03 | 1.910194E-03 | -1.123441E-03 | 3.55935E-04 | -4.21E-05 | -6.06E-06 | 2.62E-06 |
| 15 | 0 | 9.2278E-04 | -4.86473E-04 | 2.35583E-04 | -1.07237E-04 | 3.09E-05 | -5.57E-06 | 6.05E-07 |
| 16 | 0 | -2.369001E-03 | 6.45723E-04 | 6.01E-05 | -7.27E-05 | 1.91E-05 | -2.64E-06 | 2.09E-07 |
| 17 | 0 | -2.9414593E-02 | 6.666487E-03 | -7.99631E-04 | -3.15E-05 | 3.11E-05 | -5.58E-06 | 5.11E-07 |
| 18 | 0 | -2.7210132E-02 | 7.181495E-03 | -1.617686E-03 | 2.97276E-04 | -4.21E-05 | 4.35E-06 | -3.04E-07 |

| surface | A18 | A20 |
|---|---|---|
| 4 | 2.87E-10 | -5.24E-12 |
| 5 | 3.98E-09 | -1.18E-10 |
| 6 | -4.81E-08 | 1.25E-09 |
| 7 | -6.94E-08 | 1.94E-09 |
| 9 | -9.49E-09 | 2.06E-10 |
| 10 | 1.88E-07 | -3.89E-09 |
| 11 | 5.54E-07 | -1.26E-08 |
| 12 | 1.57E-06 | -3.87E-08 |
| 13 | 1.11E-06 | -2.64E-08 |
| 14 | -3.14E-07 | 1.32E-08 |
| 15 | -3.65E-08 | 9.34E-10 |
| 16 | -8.84E-09 | 1.54E-10 |
| 17 | -2.44E-08 | 4.8E-10 |
| 18 | 1.27E-08 | -2.39E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 14 | mm | 0.056 | printed | TABLE-US-00013 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 4.156 | mm | 0.0166 | printed | TABLE-US-00013 or the text next to it |
| ih | image height of the chief ray, magnitude | 16.3 deg | 4 | mm | 0.08 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, number of surfaces.
- With the printed aspheric coefficients the rays near the rim at F/3.1 are strongly aberrated, and
  no chief ray gets through at the printed half field of 16.3 degrees (it reaches the image height
  of 4.0 at about 15.2 degrees).
- **Doubtful value** `ih` (no ray gets through): printed 4.0 at 16.3 degrees; the chief ray is lost
  there with the printed aspheres and reaches 4.0 at about 15.2 degrees.
- The focus on the axis is not sharp with the printed numbers and F-number. The aspheric terms are
  printed with few digits, and rounding alone can cause this.
