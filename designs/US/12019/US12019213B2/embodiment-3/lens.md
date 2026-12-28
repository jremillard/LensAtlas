# Miniature camera lens, 8 elements, 8.735 mm, f/2.4

- lens: US12019213B2/embodiment-3
- source: US12019213B2
- example: Embodiment 3, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.735
- f_number: 2.4
- half_field_deg: 20.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It
has 8 elements and 16 aspheric surfaces. The focal length is 8.735 mm at f/2.4, with a half field of
20.5 degrees.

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
- Half field: 20.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.593 | air | stop in the patent, stop |
| 2 | 2.91 | 1.095 | 1.5444 / 55.82 | 1 in the patent, element 1, asphere |
| 3 | -13.705 | 0.1 | air | 2 in the patent, asphere |
| 4 | 25.8 | 0.322 | 1.661 / 20.53 | 3 in the patent, element 2, asphere |
| 5 | -103.549 | 0.07 | air | 4 in the patent, asphere |
| 6 | -15.715 | 0.368 | 1.5444 / 55.82 | 5 in the patent, element 3, asphere |
| 7 | -14.668 | 0.1 | air | 6 in the patent, asphere |
| 8 | -4.047 | 0.286 | 1.64 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 8.699 | 0.11 | air | 8 in the patent, asphere |
| 10 | 2.32 | 0.725 | 1.5661 / 37.71 | 9 in the patent, element 5, asphere |
| 11 | 2.229 | 1.547 | air | 10 in the patent, asphere |
| 12 | -12.638 | 0.375 | 1.5444 / 55.82 | 11 in the patent, element 6, asphere |
| 13 | -11.049 | 0.353 | air | 12 in the patent, asphere |
| 14 | -8.818 | 0.669 | 1.661 / 20.53 | 13 in the patent, element 7, asphere |
| 15 | -5.166 | 0.357 | air | 14 in the patent, asphere |
| 16 | 4.807 | 0.485 | 1.5346 / 55.69 | 15 in the patent, element 8, asphere |
| 17 | 2.876 | 0.728 | air | 16 in the patent, asphere |
| 18 | infinity | 0.21 | 1.5168 / 64.17 | 17 in the patent |
| 19 | infinity | 0.833 | air | 18 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.30771 | -8.4731E-04 | 3.8386E-04 | -4.1442E-04 | 1.8587E-04 | -3.8779E-05 | -8.385E-07 | 2.7926E-06 |
| 3 | -57.69 | 5.8343E-03 | 3.4474E-04 | -1.0649E-02 | 1.7093E-02 | -1.3385E-02 | 6.2446E-03 | -1.77E-03 |
| 4 | -99 | 1.551E-02 | -1.8218E-02 | 6.176E-03 | -2.7602E-05 | 2.2034E-03 | -3.2366E-03 | 1.5817E-03 |
| 5 | -98.091 | 2.9052E-02 | -6.2623E-02 | 7.4393E-02 | -7.0028E-02 | 5.3218E-02 | -2.8637E-02 | 9.6214E-03 |
| 6 | -99 | 9.2576E-03 | -4.7629E-02 | 8.2151E-02 | -8.2431E-02 | 5.3834E-02 | -2.1867E-02 | 5.1062E-03 |
| 7 | 55.185 | -4.0453E-02 | 2.1513E-02 | 1.2154E-02 | -3.9473E-02 | 4.1371E-02 | -2.2272E-02 | 6.2374E-03 |
| 8 | -14.485 | 5.6251E-02 | -4.1931E-02 | 4.0765E-02 | -5.4409E-02 | 6.0296E-02 | -4.097E-02 | 1.5821E-02 |
| 9 | 30.065 | 2.8371E-02 | 6.5098E-02 | -1.24E-01 | 1.3702E-01 | -9.9942E-02 | 5.0812E-02 | -1.8751E-02 |
| 10 | -12.287 | 2.2337E-02 | 1.7736E-02 | -3.8587E-02 | 4.7882E-02 | -3.9661E-02 | 2.4314E-02 | -1.0774E-02 |
| 11 | -7.3249 | 6.555E-02 | -4.5052E-02 | 5.2178E-02 | -5.9028E-02 | 5.0277E-02 | -2.5255E-02 | 5.1382E-03 |
| 12 | 43.123 | 1.8265E-02 | -3.3747E-02 | 3.9881E-02 | -3.3717E-02 | 1.9647E-02 | -7.6615E-03 | 1.8957E-03 |
| 13 | 8.5893 | 4.5965E-02 | -6.6703E-02 | 5.8739E-02 | -3.6089E-02 | 1.5313E-02 | -4.3645E-03 | 7.8836E-04 |
| 14 | -84.785 | 4.2194E-02 | -6.3394E-02 | 4.3147E-02 | -2.1344E-02 | 7.4496E-03 | -1.7966E-03 | 2.8323E-04 |
| 15 | 2.3084 | 5.085E-02 | -5.1999E-02 | 3.0721E-02 | -1.3115E-02 | 3.9666E-03 | -8.3075E-04 | 1.1399E-04 |
| 16 | -13.568 | -3.0303E-02 | -4.8094E-03 | 7.0666E-03 | -2.6688E-03 | 5.74E-04 | -7.6201E-05 | 6.164E-06 |
| 17 | -13.382 | -2.3971E-02 | -1.9232E-03 | 3.2517E-03 | -1.1695E-03 | 2.3959E-04 | -3.0861E-05 | 2.4871E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -3.5999E-07 | -1.1784E-10 |
| 3 | 2.8401E-04 | -1.9898E-05 |
| 4 | -3.3879E-04 | 2.7083E-05 |
| 5 | -1.7775E-03 | 1.371E-04 |
| 6 | -5.8076E-04 | 1.9343E-05 |
| 7 | -7.81E-04 | 2.239E-05 |
| 8 | -3.1774E-03 | 2.5503E-04 |
| 9 | 4.7855E-03 | -6.1634E-04 |
| 10 | 3.0111E-03 | -3.8337E-04 |
| 11 | 7.4748E-04 | -3.7233E-04 |
| 12 | -2.6808E-04 | 1.6588E-05 |
| 13 | -8.09E-05 | 3.5731E-06 |
| 14 | -2.6145E-05 | 1.0705E-06 |
| 15 | -9.1416E-06 | 3.2271E-07 |
| 16 | -2.791E-07 | 5.429E-09 |
| 17 | -1.149E-07 | 2.3136E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.735 | mm | 0.0349 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.5 deg | 3.282 | mm | 0.0656 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
