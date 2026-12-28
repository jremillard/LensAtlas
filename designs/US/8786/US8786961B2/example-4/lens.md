# Miniature camera lens, 6 elements, 4.35 mm, f/2

- lens: US8786961B2/example-4
- source: US8786961B2
- example: Example 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.35
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.35 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 5.521 | 1.02 | 1.5447 / 56.2 | element 1, asphere |
| 3 | -8.148 | 0 | air | asphere |
| 4 | infinity | 0.09 | air | stop |
| 5 | 2.748 | 0.31 | 1.632 / 23.4 | element 2, asphere |
| 6 | 1.835 | 0.49 | air | asphere |
| 7 | 8.016 | 0.3 | 1.632 / 23.4 | element 3, asphere |
| 8 | 2.575 | 0.05 | air | asphere |
| 9 | 2.108 | 0.86 | 1.5447 / 56.2 | element 4, asphere |
| 10 | 5.111 | 0.34 | air | asphere |
| 11 | 15.383 | 1.29 | 1.5447 / 56.2 | element 5, asphere |
| 12 | -1.252 | 0.31 | air | asphere |
| 13 | 5.562 | 0.5 | 1.5447 / 56.2 | element 6, asphere |
| 14 | 1.068 | 0.9 | air | asphere |
| 15 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 16 | infinity | 0.490921 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.853 | -1.6335E-03 | 9.2276E-04 | -3.9844E-03 | 2.2407E-03 | -5.2625E-04 | 0 | 0 |
| 3 | -50 | -3.1717E-02 | 4.6874E-02 | -4.6065E-02 | 2.1092E-02 | -4.3138E-03 | 0 | 0 |
| 5 | -16.563 | -1.9297E-02 | 3.0719E-02 | -2.8695E-02 | 9.2443E-03 | -1.6473E-03 | 0 | 0 |
| 6 | -6.4813 | -9.8109E-03 | 4.9764E-03 | -5.8013E-03 | -8.0442E-05 | -4.6162E-04 | 0 | 0 |
| 7 | 10.792 | -4.746E-02 | 7.9463E-04 | -8.3587E-03 | 1.7422E-04 | 6.1547E-04 | 0 | 0 |
| 8 | -37.428 | -1.4489E-02 | -7.2633E-03 | 9.8804E-04 | -1.249E-03 | 5.3451E-04 | 0 | 0 |
| 9 | -23.882 | -1.5022E-02 | 4.5824E-03 | -7.946E-05 | -1.1908E-04 | 1.0122E-05 | 0 | 0 |
| 10 | -46.853 | -2.7299E-02 | -6.3287E-04 | -1.9122E-04 | 3.35E-05 | 2.026E-05 | 0 | 0 |
| 11 | 41.808 | -2.6425E-02 | 1.8815E-03 | -7.8733E-05 | 3.0782E-05 | 5.0967E-07 | 0 | 0 |
| 12 | -4.012 | -4.3012E-02 | 1.707E-02 | -6.3236E-03 | 1.9992E-03 | -2.2622E-04 | -7.6032E-06 | 2.0144E-06 |
| 13 | -9.7036 | -6.4042E-02 | 1.4734E-02 | -1.7843E-03 | -6.9839E-06 | 2.8243E-05 | -2.2391E-06 | 0 |
| 14 | -4.1187 | -3.9164E-02 | 1.0195E-02 | -1.8686E-03 | 1.9507E-04 | -1.0375E-05 | 2.0728E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.35 | mm | 0.0174 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.49 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Image height 3.564 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
