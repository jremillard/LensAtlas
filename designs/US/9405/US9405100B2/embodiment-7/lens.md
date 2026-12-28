# Miniature camera lens, 6 elements, 3.75 mm, f/2.25

- lens: US9405100B2/embodiment-7
- source: US9405100B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.75
- f_number: 2.25
- half_field_deg: 37.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical lens
system". It has 6 elements and 12 aspheric surfaces. The focal length is 3.75 mm at f/2.25, with a
half field of 37.6 degrees.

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
- Half field: 37.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.23 | air | stop |
| 2 | 1.551 | 0.432 | 1.544 / 55.9 | element 1, asphere |
| 3 | 7.794 | 0.078 | air | asphere |
| 4 | infinity | 0.154 | air |  |
| 5 | -5.031 | 0.25 | 1.64 / 23.3 | element 2, asphere |
| 6 | 8.923 | 0.178 | air | asphere |
| 7 | 3.714 | 0.514 | 1.544 / 55.9 | element 3, asphere |
| 8 | -20.315 | 0.522 | air | asphere |
| 9 | -1.856 | 0.572 | 1.544 / 55.9 | element 4, asphere |
| 10 | -0.92 | 0.039 | air | asphere |
| 11 | -4.324 | 0.318 | 1.64 / 23.3 | element 5, asphere |
| 12 | -7.378 | 0.086 | air | asphere |
| 13 | 4.222 | 0.472 | 1.535 / 56.3 | element 6, asphere |
| 14 | 0.996 | 0.7 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.263 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.044079 | 1.749E-02 | 4.9271E-03 | 1.2641E-01 | -5.1819E-01 | 9.367E-01 | -6.4751E-01 | 0 |
| 3 | 50 | 9.4783E-04 | 5.8422E-02 | -2.9751E-01 | 6.3338E-01 | -8.8581E-01 | 2.6447E-01 | 0 |
| 5 | -1.0643 | 2.2373E-02 | 2.4605E-01 | -9.9335E-01 | 2.0612E+00 | -2.6879E+00 | 1.2659E+00 | 0 |
| 6 | -84.921 | -4.9248E-02 | 4.5161E-01 | -1.0749E+00 | 1.7513E+00 | -1.7291E+00 | 7.3759E-01 | 0 |
| 7 | -1.3118 | -2.3211E-01 | 2.6588E-01 | -4.8494E-01 | 6.2343E-01 | -4.7955E-01 | 1.591E-01 | 0 |
| 8 | 1 | -1.1809E-01 | -1.7947E-02 | 1.8494E-02 | -2.3733E-03 | 3.4599E-03 | 0 | 0 |
| 9 | -0.57148 | -4.059E-02 | -1.2965E-01 | -6.9615E-03 | 2.6027E-01 | -1.7903E-01 | 3.5718E-02 | 0 |
| 10 | -1.0341 | 1.2497E-01 | -2.0774E-01 | 1.0877E-01 | 2.0113E-02 | -1.9185E-02 | 2.3228E-03 | 0 |
| 11 | -1.2747 | -9.6189E-03 | -6.6101E-03 | -1.9492E-03 | -8.6543E-04 | -5.6726E-05 | 0 | 0 |
| 12 | -8.2998 | -2.0558E-02 | -3.2392E-03 | -8.0848E-04 | -3.8551E-05 | 8.0891E-05 | 0 | 0 |
| 13 | -84.741 | -1.5776E-01 | -9.1813E-03 | 9.8789E-02 | -7.7556E-02 | 2.7755E-02 | -4.75E-03 | 3.1387E-04 |
| 14 | -5.1944 | -1.3667E-01 | 7.454E-02 | -2.8848E-02 | 7.2957E-03 | -1.2091E-03 | 1.1933E-04 | -5.2507E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.75 | mm | 0.015 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.47 | mm | 0.0278 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.99 | mm | 0.0399 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.81 | mm | 0.0465 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.76 | mm | 0.0221 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -17.02 | mm | 0.136 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.57 | mm | 0.0206 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
