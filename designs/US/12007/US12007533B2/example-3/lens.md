# Miniature camera lens, 7 elements, 4.26 mm, f/1.49

- lens: US12007533B2/example-3
- source: US12007533B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.26
- f_number: 1.49
- half_field_deg: 43.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly including seven lenses of +−++−+−, ++−+−+−, +−−+−+−, +−+−++− or +−++++− refractive powers".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.26 mm at f/1.49, with a half field
of 43.3 degrees.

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
- Half field: 43.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.62 | air | stop in the patent, stop |
| 2 | 1.9277 | 0.7886 | 1.56 / 58.4 | 1 in the patent, element 1, asphere |
| 3 | 4.9703 | 0.0579 | air | 2 in the patent, asphere |
| 4 | 8.4599 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 5.1708 | 0.1573 | air | 4 in the patent, asphere |
| 6 | 5.0132 | 0.23 | 1.62 / 23.5 | 5 in the patent, element 3, asphere |
| 7 | 4.5678 | 0.2344 | air | 6 in the patent, asphere |
| 8 | 55.0824 | 0.5711 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -7.3033 | 0.5292 | air | 8 in the patent, asphere |
| 10 | 3.349 | 0.2645 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 2.921 | 0.2221 | air | 10 in the patent, asphere |
| 12 | 8.5867 | 0.4915 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -3.7141 | 0.7047 | air | 12 in the patent, asphere |
| 14 | -3.6741 | 0.23 | 1.54 / 55.9 | 13 in the patent, element 7, asphere |
| 15 | 2.4675 | 0.168 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.2407 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2398 | -7.4461E-03 | 1.2968E-02 | -3.2655E-02 | 3.7772E-02 | -2.2688E-02 | 3.6441E-03 | 2.9944E-03 |
| 3 | -1 | -1.4289E-02 | -5.378E-02 | -4.804E-02 | 2.4182E-01 | -2.924E-01 | 1.8205E-01 | -6.4877E-02 |
| 4 | -2.9789 | 1.2517E-02 | -9.3567E-02 | 7.8983E-02 | 2.3148E-02 | -2.2577E-02 | -4.8757E-02 | 5.8787E-02 |
| 5 | 1.9285 | 2.6331E-02 | -1.432E-03 | -1.9087E-01 | 8.0723E-01 | -1.5859E+00 | 1.7918E+00 | -1.1968E+00 |
| 6 | -19.1186 | -3.2635E-02 | 2.6911E-02 | -1.7368E-01 | 4.7315E-01 | -7.8624E-01 | 8.3218E-01 | -5.4897E-01 |
| 7 | 7.3677 | -6.0016E-02 | 3.8345E-02 | -1.413E-01 | 3.5882E-01 | -6.2117E-01 | 7.1611E-01 | -5.1461E-01 |
| 8 | 16.9854 | -4.3348E-02 | 3.8783E-02 | -1.9439E-01 | 4.6209E-01 | -7.4216E-01 | 7.5935E-01 | -4.7671E-01 |
| 9 | 1.838 | -4.291E-02 | -8.4758E-03 | 1.1342E-02 | -1.8478E-02 | 4.7297E-03 | 7.8346E-03 | -7.7487E-03 |
| 10 | -2.6861 | -4.0233E-02 | -8.5901E-02 | 1.3813E-01 | -9.8611E-02 | 3.4059E-02 | -3.9811E-03 | -9.0682E-04 |
| 11 | -23.1348 | 1.123E-01 | -2.9441E-01 | 3.0742E-01 | -1.8662E-01 | 6.8834E-02 | -1.5494E-02 | 2.046E-03 |
| 12 | -0.9261 | 1.1629E-01 | -1.6003E-01 | 9.4473E-02 | -3.5296E-02 | 9.2539E-03 | -1.9341E-03 | 3.1151E-04 |
| 13 | -0.2261 | 1.1788E-01 | -5.2915E-02 | -3.4792E-03 | 1.4349E-02 | -6.8009E-03 | 1.5878E-03 | -2.0321E-04 |
| 14 | -0.1573 | -8.8923E-02 | 4.3355E-02 | -1.414E-02 | 4.5955E-03 | -1.1045E-03 | 1.6526E-04 | -1.4552E-05 |
| 15 | -0.5379 | -1.6779E-01 | 9.311E-02 | -3.9798E-02 | 1.1749E-02 | -2.3276E-03 | 2.9898E-04 | -2.3686E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.6841E-03 | 2.4941E-04 |
| 3 | 1.2817E-02 | -1.1237E-03 |
| 4 | -2.3424E-02 | 3.2728E-03 |
| 5 | 4.3658E-01 | -6.6369E-02 |
| 6 | 2.056E-01 | -3.2747E-02 |
| 7 | 2.0826E-01 | -3.5619E-02 |
| 8 | 1.6508E-01 | -2.3841E-02 |
| 9 | 2.7298E-03 | -3.4986E-04 |
| 10 | 3.2479E-04 | -2.7775E-05 |
| 11 | -1.418E-04 | 3.7858E-06 |
| 12 | -3.0822E-05 | 1.2991E-06 |
| 13 | 1.3639E-05 | -3.763E-07 |
| 14 | 6.9386E-07 | -1.3874E-08 |
| 15 | 1.0463E-06 | -1.9655E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.26 | mm | 0.017 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.12 | mm | 0.041 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.53 | mm | 0.164 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -100 | mm | 0.8 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 11.85 | mm | 0.0948 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -45.55 | mm | 0.364 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 4.82 | mm | 0.0386 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.71 | mm | 0.0217 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 43.3 deg | 4.12 | mm | 0.0824 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element3` (calculated -103.349): weak element with index printed to two
  decimals (calc -103.35 vs -100).
- **Doubtful value** `ih` (calculated 4.02787): the printed height may be that of the image sensor,
  or a rounded field angle.
