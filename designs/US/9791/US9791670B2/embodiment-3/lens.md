# Wide-angle lens, 6 elements, 1.22 mm, f/2.29

- lens: US9791670B2/embodiment-3
- source: US9791670B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.22
- f_number: 2.29
- half_field_deg: 59.3
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens, image capturing
device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.22
mm at f/2.29, with a half field of 59.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 59.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2 | 0.24 | 1.544 / 55.9 | element 1, asphere |
| 2 | 0.623 | 0.558 | air | asphere |
| 3 | 1.234 | 0.401 | 1.639 / 23.5 | element 2, asphere |
| 4 | 1.55 | 0.214 | air | asphere |
| 5 | infinity | -0.052 | air | stop |
| 6 | 1.457 | 0.359 | 1.544 / 55.9 | element 3, asphere |
| 7 | -5.78 | 0.037 | air | asphere |
| 8 | 4.765 | 0.532 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.624 | 0.052 | air | asphere |
| 10 | -1.116 | 0.26 | 1.639 / 23.5 | element 5, asphere |
| 11 | 1.678 | 0.122 | air | asphere |
| 12 | 0.694 | 0.493 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.161 | 0.4 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.266 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.6651 | 4.9732E-02 | -1.4418E-01 | 1.2291E-01 | -4.9994E-02 | 6.9888E-03 | 0 |
| 2 | -0.74191 | 3.1281E-02 | -3.0106E-01 | -5.5456E-01 | 6.6756E-01 | -1.4797E-01 | 0 |
| 3 | 0.15808 | -2.9219E-01 | -6.9012E-02 | -8.801E-01 | 3.8858E+00 | -3.4025E+00 | 0 |
| 4 | -49.821 | 2.1238E+00 | -1.4986E+01 | 1.3307E+02 | -5.9453E+02 | 1.2908E+03 | 0 |
| 6 | -41.944 | 1.7435E+00 | -7.8759E+00 | 2.9283E+01 | -3.1698E+01 | -1.5926E+02 | 0 |
| 7 | 77.108 | -1.5372E+00 | 4.1014E-02 | -1.7734E+01 | 1.0875E+02 | -2.4371E+02 | 0 |
| 8 | -20.23 | -1.402E+00 | 1.3879E-01 | -1.9381E+01 | 4.2267E+01 | 0 | 0 |
| 9 | -1.0363 | 3.3735E+00 | -3.2539E+01 | 1.4231E+02 | -3.3557E+02 | 3.4845E+02 | 0 |
| 10 | 0.27882 | 3.3679E+00 | -3.0602E+01 | 1.157E+02 | -2.5375E+02 | 2.6826E+02 | -6.0171E+01 |
| 11 | -89.105 | 2.4872E-01 | -2.2698E+00 | 5.6244E+00 | -7.8399E+00 | 5.8524E+00 | -1.7946E+00 |
| 12 | -7.6251 | -2.2356E-01 | 1.879E-01 | 3.0428E-02 | -2.2646E-01 | 1.5386E-01 | -3.1275E-02 |
| 13 | -0.4922 | -5.8941E-01 | 4.7706E-01 | -3.3868E-01 | 1.5986E-01 | -5.13E-02 | 7.5929E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.22 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -1.77 | mm | 0.0142 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.34 | mm | 0.0507 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.18 | mm | 0.0174 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.05 | mm | 0.0084 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.01 | mm | 0.00808 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 2.31 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
