# Miniature camera lens, 5 elements, 4.76 mm

- lens: US9568711B2/example-5
- source: US9568711B2
- example: Example 5, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 2.5
- half_field_deg: 30.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 5 elements and 10 aspheric surfaces. The focal length is
4.76 mm.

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
- Half field: 30.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.19 | air | stop |
| 2 | 1.5636 | 0.52 | 1.54488 / 54.87 | element 1, asphere |
| 3 | -5.5484 | 0.05 | air | asphere |
| 4 | 43.0019 | 0.31 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.8667 | 0.54 | air | asphere |
| 6 | -43.1588 | 0.31 | 1.63351 / 23.63 | element 3, asphere |
| 7 | 8.3287 | 0.28 | air | asphere |
| 8 | -2.4781 | 1.03 | 1.54488 / 54.87 | element 4, asphere |
| 9 | -1.306 | 0.3 | air | asphere |
| 10 | 8.6543 | 0.35 | 1.54488 / 54.87 | element 5, asphere |
| 11 | 1.4376 | 0.61 | air | asphere |
| 12 | infinity | 0.34 | 1.567 / 37.8 |  |
| 13 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.22106787 | -4.7479009E-02 | 4.9472455E-01 | -3.2673665E+00 | 2.0657354E+01 | -1.0771388E+02 | 4.1471883E+02 | -1.1511174E+03 |
| 3 | -51.205345 | -6.2295247E-02 | 4.7552775E-01 | -7.6325443E-01 | -8.2407301E-01 | 4.4728832E+00 | -4.5010214E+00 | -1.8948837E+00 |
| 4 | 93.975404 | -1.1004176E-02 | 1.185042E-01 | -3.6141071E-01 | 5.495679E+00 | -4.2982674E+01 | 1.861491E+02 | -5.26035E+02 |
| 5 | -0.950403651 | 3.7579011E-02 | -4.216841E-01 | 1.2522031E+00 | -2.307515E+00 | 9.3337887E-01 | 4.1412715E+00 | -6.3553808E+00 |
| 6 | -6500567.5 | -9.6003061E-02 | 4.141248E-01 | -2.286899E+00 | 3.8390546E+00 | -1.3473772E+00 | -5.8290281E+00 | 9.0843136E+00 |
| 7 | 60.807516 | 2.5319802E-02 | -3.9245775E-01 | 2.3880922E+00 | -1.4258939E+01 | 5.7256139E+01 | -1.657735E+02 | 3.5347866E+02 |
| 8 | -0.952067969 | -1.7538014E-02 | 1.4852538E-01 | 3.8518716E-01 | -3.7759798E+00 | 1.4875115E+01 | -3.9123672E+01 | 7.3013593E+01 |
| 9 | -1.5462111 | -3.5894889E-02 | 3.7282934E-01 | -6.1413296E-01 | 2.4652345E+00 | -8.7946384E+00 | 2.0277723E+01 | -3.2585948E+01 |
| 10 | -0.62214592 | -5.7090961E-02 | 1.7278362E-01 | -7.1388819E-01 | 1.8420555E+00 | -3.7799211E+00 | 6.0445732E+00 | -7.1872859E+00 |
| 11 | -0.86827419 | 3.9518774E-02 | -7.611288E-01 | 1.0890049E+00 | -1.2032001E+00 | 1.5575984E+00 | -2.0989216E+00 | 2.2578305E+00 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 2 | 2.3265038E+03 | -3.4558374E+03 | 3.7541017E+03 | -2.9062541E+03 | 1.5160996E+03 | -4.7608915E+02 | 6.7733294E+01 |
| 3 | 4.6005521E+00 | -6.3863052E-01 | 3.5440722E+00 | -1.2498179E+01 | 1.2372184E+01 | -4.9116116E+00 | 6.2806202E-01 |
| 4 | 1.0535491E+03 | -1.546641E+03 | 1.6648914E+03 | -1.2784153E+03 | 6.6040109E+02 | -2.0471803E+02 | 2.8643522E+01 |
| 5 | 1.9013566E+00 | 1.1985057E-01 | 3.8732049E+00 | -3.8458387E+00 | -9.9640353E-01 | 2.5284677E+00 | -9.0486274E-01 |
| 6 | -2.0271869E+00 | -3.0400988E+00 | -2.5324898E+00 | 7.0799512E+00 | -4.2806139E+00 | 1.2803285E+00 | -4.8032618E-01 |
| 7 | -5.5582586E+02 | 6.4212125E+02 | -5.3717061E+02 | 3.1597882E+02 | -1.2365892E+02 | 2.8925276E+01 | -3.1308707E+00 |
| 8 | -1.0005208E+02 | 1.0135944E+02 | -7.4783387E+01 | 3.9197691E+01 | -1.391634E+01 | 2.9295298E+00 | -2.2904129E-01 |
| 9 | 3.8299017E+01 | -3.3287007E+01 | 2.1095256E+01 | -9.4263319E+00 | 2.8009064E+00 | -4.9514387E-01 | 3.9331724E-02 |
| 10 | 6.2265456E+00 | -3.8872444E+00 | 1.723012E+00 | -5.2753498E-01 | 1.059009E-01 | -1.2532584E-02 | 6.6277847E-04 |
| 11 | -1.7737522E+00 | 1.0006571E+00 | -4.012607E-01 | 1.1181827E-01 | -2.0643608E-02 | 2.2764249E-03 | -1.132754E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.33 | mm | 0.006 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Misprint corrected: surface 8, A11. The table gives -1.0135944E+02, and this file uses
  1.0135944E+02 (another sign). Of all changes of one number it makes the picture sharpest: the blur
  on the axis is about 26 times smaller, and over the field more than 100 times.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
- Edge of the field: with the printed numbers no ray through the center of the stop gets there.
  Rays that enter at more than 18.6 degrees are totally reflected at surface 11. A11 of surface 8
  (-1.0135944E+02) probably has the wrong sign: with a plus the light gets through to the edge and
  the image is sharp. The numbers were compared with the text and stay as printed.
