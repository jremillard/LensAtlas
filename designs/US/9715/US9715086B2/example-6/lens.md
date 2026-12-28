# Miniature camera lens, 6 elements, 5.667 mm, f/2.55

- lens: US9715086B2/example-6
- source: US9715086B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.667
- f_number: 2.55
- half_field_deg: 28.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
5.667 mm at f/2.55, with a half field of 28.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 28.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.66089 | 0.625 | 1.54436 / 56.08 | element 1, asphere |
| 2 | 1866.7791 | 0.085 | air | asphere |
| 3 | infinity | 0.046 | air | stop |
| 4 | 52.65864 | 0.6 | 1.63351 / 23.63 | element 2, asphere |
| 5 | 2.76629 | 0.275 | air | asphere |
| 6 | 5.02501 | 0.4 | 1.54436 / 56.08 | element 3, asphere |
| 7 | 4.52507 | 0.85 | air | asphere |
| 8 | -5.99366 | 0.59 | 1.54436 / 56.08 | element 4, asphere |
| 9 | -1.71876 | 0.266 | air | asphere |
| 10 | -4.79366 | 0.52 | 1.63351 / 23.63 | element 5, asphere |
| 11 | 15.25412 | 0.251 | air | asphere |
| 12 | -2.808 | 0.583 | 1.54436 / 56.08 | element 6, asphere |
| 13 | -9.97641 | 0.211 | air | asphere |
| 14 | infinity | 0.21 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.393 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.749293 | -3.2777693E-01 | 3.33077E+00 | -1.448761E+01 | 2.9478658E+01 | -2.0590948E+01 | -2.1362401E+01 | 4.0247058E+01 |
| 2 | -5.4523794 | -3.4401602E-01 | 3.6903564E+00 | -1.9904609E+01 | 6.0707502E+01 | -1.034488E+02 | 7.9178067E+01 | 2.5390542E+01 |
| 4 | -336.32739 | -1.0582467E-01 | 2.254856E-01 | 1.6066501E-01 | -1.6662658E+00 | 3.2171721E+00 | -1.1788525E+00 | -3.4722447E+00 |
| 5 | -20.202039 | 8.1375138E-02 | 7.5116875E-01 | -8.9586433E+00 | 4.1141714E+01 | -1.1012778E+02 | 1.9526476E+02 | -2.2058701E+02 |
| 6 | 9.170549 | -1.0798422E-01 | -2.7096685E-01 | -5.8664216E-01 | 5.0739266E+00 | -8.1383436E+00 | -1.8550421E+00 | 1.4027725E+01 |
| 7 | 17.174546 | -3.9832084E-01 | 1.7308101E+00 | -4.322204E+00 | 4.2969061E+00 | 1.9697273E+00 | -5.9976598E+00 | -2.2006107E+00 |
| 8 | -165.30053 | -2.7680891E-01 | 9.3918964E-01 | -2.8730839E+00 | 4.8376935E+00 | -3.1966009E+00 | -8.6141138E-01 | 1.9373701E+00 |
| 9 | -1.16789934 | -1.1126496E-01 | 2.1676287E-01 | -1.6154412E+00 | 5.6354768E+00 | -8.6003615E+00 | 7.5602629E+00 | -5.0610634E+00 |
| 10 | -4.2013726 | -3.647294E-01 | -6.5921877E-01 | 2.6579579E+00 | -1.3580734E+00 | -1.3723089E+00 | 7.4273635E-01 | 7.7580389E-01 |
| 11 | -6.6426851 | -6.8537285E-01 | 1.4844801E-01 | 4.8718473E-01 | 6.6732056E-01 | -1.2069954E+00 | 1.7774759E-01 | 2.6572743E-01 |
| 12 | -26.64741 | -1.9119717E-01 | -1.9995672E+00 | 3.6413747E+00 | -1.3198112E+00 | -9.7689689E-01 | 5.1780198E-01 | 2.6318409E-01 |
| 13 | -4.4503748 | -1.3357429E-01 | 8.6499321E-02 | -1.6487384E-02 | 1.2159568E-02 | 5.5833912E-02 | -8.3869275E-02 | 3.7141611E-02 |

| surface | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|
| 1 | -3.8948357E+00 | -1.7143138E+01 | -1.7663133E+01 | 4.3531178E+01 | -2.6748494E+01 | 5.5957936E+00 |
| 2 | -9.1070268E+01 | 2.9551008E+01 | 6.3929108E+01 | -7.4730596E+01 | 3.2203536E+01 | -5.1336842E+00 |
| 4 | 3.9352677E+00 | -6.8584382E-01 | 2.8284276E-01 | -1.7394286E+00 | 1.312474E+00 | -2.7470453E-01 |
| 5 | 8.9120697E+01 | 1.6345111E+02 | -3.0269305E+02 | 2.0580246E+02 | -5.4130121E+01 | 1.0368603E+00 |
| 6 | -1.0966577E+00 | -1.5611491E+01 | -3.3334477E+00 | 2.7725347E+01 | -2.0331231E+01 | 4.4513008E+00 |
| 7 | 9.1107322E+00 | 3.5459235E-02 | -7.9850529E+00 | 1.3092864E+00 | 4.3970455E+00 | -2.0262626E+00 |
| 8 | -6.4423077E-01 | 3.327012E-01 | -1.8470867E-01 | -3.6165863E-01 | 3.6558029E-01 | -8.9161435E-02 |
| 9 | 2.3804786E+00 | 3.412782E-01 | -1.3243387E+00 | 6.9838182E-01 | -1.2537822E-01 | 1.8979327E-03 |
| 10 | -3.9543925E-01 | -2.0238045E-01 | 1.1623658E-01 | 1.0175524E-02 | -8.259098E-03 | -4.6591735E-05 |
| 11 | 6.1528506E-03 | -5.7978649E-02 | -1.1853329E-02 | 8.2625541E-03 | 2.8276997E-03 | -1.0913728E-03 |
| 12 | -1.5029431E-01 | -4.5372989E-02 | 3.7647525E-02 | -5.6871969E-03 | -2.4882787E-04 | 6.6017721E-05 |
| 13 | -4.3855914E-03 | 4.0962173E-04 | -8.7108427E-04 | 2.4304751E-04 | 7.5748729E-06 | -6.0009977E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.667 | mm | 0.0227 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.742 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
