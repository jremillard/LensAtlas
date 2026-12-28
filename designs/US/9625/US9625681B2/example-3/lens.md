# Miniature camera lens, 5 elements, 4.198 mm, f/2.41

- lens: US9625681B2/example-3
- source: US9625681B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.198
- f_number: 2.41
- half_field_deg: 35
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
provided with the same". It has 5 elements and 10 aspheric surfaces. The focal length is 4.198 mm at
f/2.41, with a half field of 35 degrees.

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
- Half field: 35.0 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.329 | air | stop |
| 2 | 1.32502 | 0.498 | 1.544 / 55.9 | element 1, asphere |
| 3 | -6.39502 | 0.055 | air | asphere |
| 4 | -13.43033 | 0.2 | 1.634 / 23.8 | element 2, asphere |
| 5 | 2.02977 | 0.407 | air | asphere |
| 6 | -20.07914 | 0.224 | 1.634 / 23.8 | element 3, asphere |
| 7 | -7.41746 | 0.876 | air | asphere |
| 8 | -17.49205 | 0.391 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.8778 | 0.143 | air | asphere |
| 10 | -1.15602 | 0.205 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.18741 | 1.1 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.000411 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.4887066 | 2.4057431E-01 | -8.1154332E-02 | -5.5692811E-03 | 3.0343883E-02 | 1.7357156E-01 | -1.4997032E-01 |
| 3 | -204.72622 | 2.4014645E-02 | 4.7196342E-02 | -2.3507685E-04 | 4.5058668E-02 | -1.9809017E-01 | 8.847246E-02 |
| 4 | 128.38531 | 7.7315613E-03 | 1.6196312E-01 | -7.6843673E-02 | -1.0880257E-01 | -1.1579168E-01 | 1.6672223E-01 |
| 5 | 3.5786401 | -1.55923E-01 | 3.0962513E-01 | -3.2704077E-01 | 5.0389271E-02 | -3.0777038E-02 | 1.5716758E-01 |
| 6 | 532.95407 | -2.4368213E-01 | 1.3070219E-01 | -2.0751928E-01 | 1.8803017E-01 | 5.307549E-01 | -4.5361889E-01 |
| 7 | 57.107139 | -1.8343421E-01 | 1.0382915E-01 | -7.9873656E-02 | 6.4440668E-02 | 2.2894711E-01 | -9.2138306E-02 |
| 8 | 95.262968 | -1.824376E-01 | 7.7594938E-02 | -5.3650777E-02 | 7.1871384E-03 | -9.5478118E-04 | 2.0825439E-03 |
| 9 | -3.4355781 | -4.974051E-02 | 4.4986356E-02 | -2.5590476E-02 | 7.9016391E-03 | 2.8862971E-04 | -4.6087356E-04 |
| 10 | -4.7189675 | 2.4879091E-02 | -7.1722005E-03 | 1.883656E-03 | -1.137496E-04 | -1.1859333E-05 | 1.1300339E-06 |
| 11 | -31.770637 | -6.9016962E-02 | 1.4153212E-02 | -3.4211094E-03 | 2.4031438E-04 | -4.1393964E-07 | 6.683037E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.198 | mm | 0.0168 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.298 | mm | 0.006 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
