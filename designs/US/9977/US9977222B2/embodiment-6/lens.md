# Miniature camera lens, 6 elements, 3.92 mm, f/2.25

- lens: US9977222B2/embodiment-6
- source: US9977222B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.92
- f_number: 2.25
- half_field_deg: 39.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.92 mm at f/2.25, with a half field of 39.3 degrees.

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
- Half field: 39.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.301 | air | stop |
| 2 | 1.367 | 0.483 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.732 | 0.117 | air | asphere |
| 4 | 8.976 | 0.23 | 1.639 / 23.3 | element 2, asphere |
| 5 | 2.686 | 0.173 | air | asphere |
| 6 | infinity | 0.032 | air |  |
| 7 | 4.789 | 0.351 | 1.544 / 55.9 | element 3, asphere |
| 8 | -22.549 | 0.281 | air | asphere |
| 9 | -1.755 | 0.31 | 1.639 / 23.3 | element 4, asphere |
| 10 | -2.066 | 0.237 | air | asphere |
| 11 | 2.787 | 0.357 | 1.544 / 55.9 | element 5, asphere |
| 12 | 2.561 | 0.295 | air | asphere |
| 13 | 2.65 | 0.603 | 1.535 / 55.8 | element 6, asphere |
| 14 | 1.615 | 0.5 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.311 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.45055 | -2.6542E-02 | -1.7588E-02 | 1.1914E-01 | -4.9454E-01 | 7.1251E-01 | -4.2279E-01 | 0 |
| 3 | -5.4007 | -1.2343E-01 | 2.1354E-01 | -3.5633E-01 | 6.3664E-01 | -8.0996E-01 | 3.3622E-01 | 0 |
| 4 | -90 | -2.7112E-01 | 7.4281E-01 | -1.1026E+00 | 1.4849E+00 | -1.5314E+00 | 7.0493E-01 | 0 |
| 5 | -46.7 | 4.6944E-02 | -4.569E-02 | 8.3817E-01 | -1.6482E+00 | 1.5051E+00 | -4.3396E-01 | 0 |
| 7 | -0.15649 | -1.5983E-01 | -7.2869E-02 | 4.1132E-01 | -1.0005E+00 | 1.1333E+00 | -3.4795E-01 | 0 |
| 8 | 33.789 | -4.1828E-02 | -1.1397E-01 | 1.2793E-01 | -1.24E-01 | -8.306E-02 | 3.5867E-01 | -1.6221E-01 |
| 9 | -1.5694 | 9.6142E-02 | -3.3084E-01 | 7.7711E-01 | -1.1501E+00 | 9.6543E-01 | -3.2786E-01 | 0 |
| 10 | -2.7587 | 5.9182E-02 | -3.7988E-01 | 8.5004E-01 | -1.0617E+00 | 8.3945E-01 | -3.6514E-01 | 6.4096E-02 |
| 11 | -2.3304 | 1.0005E-02 | -2.3741E-01 | 1.851E-01 | -4.7027E-02 | -2.799E-02 | 1.8361E-02 | -2.7186E-03 |
| 12 | -26.643 | 1.2087E-01 | -2.8776E-01 | 2.3166E-01 | -1.1066E-01 | 2.9726E-02 | -3.9905E-03 | 2.0049E-04 |
| 13 | -1.52 | -3.1606E-01 | 1.0721E-01 | -1.1727E-02 | -5.106E-04 | 1.3852E-04 | 6.3739E-06 | -1.3447E-06 |
| 14 | -1.032 | -2.801E-01 | 1.328E-01 | -5.2062E-02 | 1.4843E-02 | -2.6799E-03 | 2.6455E-04 | -1.0688E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.92 | mm | 0.0157 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.09 | mm | 0.0487 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 7.3 | mm | 0.0584 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -29.71 | mm | 0.238 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -130.7 | mm | 1.05 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.69 | mm | 0.0775 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
