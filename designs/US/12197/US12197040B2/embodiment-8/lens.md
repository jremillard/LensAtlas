# Miniature camera lens, 8 elements, 6.8 mm, f/1.8

- lens: US12197040B2/embodiment-8
- source: US12197040B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.8
- f_number: 1.8
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing lens system,
image capturing unit and electronic device". It has 8 elements and 16 aspheric surfaces. The focal
length is 6.8 mm at f/1.8, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.799 | air | stop |
| 2 | 2.6204 | 1.095 | 1.545 / 56.1 | element 1, asphere |
| 3 | 15.2674 | 0.167 | air | asphere |
| 4 | 13.061 | 0.335 | 1.7 / 17 | element 2, asphere |
| 5 | 5.5395 | 0.322 | air | asphere |
| 6 | infinity | 0.174 | air |  |
| 7 | 189.7075 | 0.378 | 1.66 / 20.4 | element 3, asphere |
| 8 | -94.8479 | 0.175 | air | asphere |
| 9 | -19.6633 | 0.655 | 1.544 / 56 | element 4, asphere |
| 10 | -13.1161 | 0.606 | air | asphere |
| 11 | 7.6704 | 0.463 | 1.566 / 37.4 | element 5, asphere |
| 12 | 24.1602 | 0.606 | air | asphere |
| 13 | -5.6097 | 0.37 | 1.566 / 37.4 | element 6, asphere |
| 14 | -4.2139 | 0.174 | air | asphere |
| 15 | 8.8197 | 0.491 | 1.544 / 56 | element 7, asphere |
| 16 | 2.1512 | 0.161 | air | asphere |
| 17 | 2.8292 | 0.805 | 1.544 / 56 | element 8, asphere |
| 18 | 2.925 | 0.5 | air | asphere |
| 19 | infinity | 0.21 | 1.517 / 64.2 |  |
| 20 | infinity | 0.367 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.769826 | 5.78428E-03 | 8.39328E-04 | -1.65747E-04 | 1.74522E-04 | -7.688E-05 | 1.90421E-05 | -2.21399E-06 |
| 3 | -62.3873 | -6.68837E-03 | 4.79566E-03 | -1.66609E-03 | 3.41445E-04 | -4.84816E-05 | 3.73786E-06 | 0 |
| 4 | 21.4205 | -1.82011E-02 | 1.19994E-02 | -3.74322E-03 | 5.48602E-04 | 9.37324E-05 | -4.34954E-05 | 5.9508E-06 |
| 5 | 4.68 | -1.16058E-02 | 7.023E-03 | 1.11837E-03 | -3.69655E-03 | 2.48974E-03 | -7.72298E-04 | 1.01784E-04 |
| 7 | 99 | -1.71556E-02 | -4.28787E-03 | 6.62731E-05 | 1.90646E-04 | -5.74472E-04 | 3.86572E-04 | -6.32099E-05 |
| 8 | -1 | -1.21675E-02 | -5.64321E-03 | 4.69636E-04 | -1.73889E-04 | -2.48432E-04 | 3.55669E-04 | -8.22233E-05 |
| 9 | 99 | -9.76103E-03 | 5.41803E-03 | -1.70058E-02 | 2.13431E-02 | -1.73961E-02 | 8.78029E-03 | -2.5726E-03 |
| 10 | 32.8634 | -2.15045E-02 | 1.98459E-02 | -3.14978E-02 | 2.88197E-02 | -1.62145E-02 | 5.65024E-03 | -1.18339E-03 |
| 11 | -3.52455 | -4.71293E-04 | -5.52776E-03 | -1.71407E-03 | 1.77101E-03 | -8.68301E-04 | 2.52552E-04 | -4.55509E-05 |
| 12 | -1 | 1.95033E-02 | -1.54964E-02 | 4.65441E-03 | -1.96505E-03 | 8.22179E-04 | -2.49092E-04 | 4.84212E-05 |
| 13 | -99 | 2.22462E-02 | -1.433E-02 | -1.45952E-03 | 1.99893E-03 | -5.45223E-04 | 7.96984E-05 | -7.33634E-06 |
| 14 | -71.9803 | 1.49603E-02 | -7.91367E-03 | -2.57702E-03 | 2.06747E-03 | -5.23482E-04 | 6.93016E-05 | -5.14684E-06 |
| 15 | -50.4493 | -4.70851E-02 | 2.24411E-02 | -8.75002E-03 | 2.1211E-03 | -3.23997E-04 | 3.24381E-05 | -2.16046E-06 |
| 16 | -18.0132 | -3.05266E-02 | 2.13296E-02 | -7.83613E-03 | 1.76651E-03 | -2.62939E-04 | 2.62607E-05 | -1.75711E-06 |
| 17 | -22.785 | -2.73304E-02 | 1.01305E-02 | -1.75476E-03 | 1.39773E-04 | 3.4448E-06 | -2.22032E-06 | 2.67287E-07 |
| 18 | -0.780535 | -4.60448E-02 | 9.81482E-03 | -1.8798E-03 | 2.69283E-04 | -2.69271E-05 | 1.8775E-06 | -9.44589E-08 |

| surface | A18 | A20 | A22 | A24 | A26 |
|---|---|---|---|---|---|
| 2 | 0 | 0 | 0 | 0 | 0 |
| 3 | 0 | 0 | 0 | 0 | 0 |
| 4 | 0 | 0 | 0 | 0 | 0 |
| 5 | 0 | 0 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 | 0 |
| 8 | 4.53418E-06 | 0 | 0 | 0 | 0 |
| 9 | 4.04825E-04 | -2.65735E-05 | 0 | 0 | 0 |
| 10 | 1.35837E-04 | -6.50949E-06 | 0 | 0 | 0 |
| 11 | 4.62783E-06 | -1.94189E-07 | 0 | 0 | 0 |
| 12 | -5.57706E-06 | 3.44281E-07 | -8.76989E-09 | 0 | 0 |
| 13 | 4.54008E-07 | -1.80479E-08 | 3.43445E-10 | 0 | 0 |
| 14 | 2.03814E-07 | -3.41258E-09 | 3.28655E-12 | 0 | 0 |
| 15 | 9.46722E-08 | -2.61767E-09 | 4.14298E-11 | -2.87945E-13 | 0 |
| 16 | 7.72897E-08 | -2.13232E-09 | 3.32265E-11 | -2.21031E-13 | 0 |
| 17 | -1.7695E-08 | 7.17582E-10 | -1.77578E-11 | 2.46924E-13 | -1.48219E-15 |
| 18 | 3.5618E-09 | -1.01374E-10 | 2.06057E-12 | -2.60761E-14 | 1.50569E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.8 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -14 | mm | 0.112 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 95.86 | mm | 0.767 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 69.94 | mm | 0.56 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 19.65 | mm | 0.157 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 27.3 | mm | 0.218 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.37 | mm | 0.043 | printed | TABLE-US-00021 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 40.1 | mm | 0.321 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 38.5 deg | 5.64 | mm | 0.113 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
