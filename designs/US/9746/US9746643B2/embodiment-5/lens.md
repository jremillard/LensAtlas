# Miniature camera lens, 5 elements, 4.211 mm, f/2

- lens: US9746643B2/embodiment-5
- source: US9746643B2
- example: Embodiment 5, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.211
- f_number: 2
- half_field_deg: 41
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.211 mm at
f/2, with a half field of 41 degrees.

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
- Half field: 41.0001 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.178 | air | stop |
| 2 | 2.619856579 | 0.801 | 1.565 / 58 | element 1, asphere |
| 3 | 22.44031075 | 0.359 | air | asphere |
| 4 | 9.289883667 | 0.619 | 1.565 / 58 | element 2, asphere |
| 5 | -5.860242904 | 0.257 | air | asphere |
| 6 | -1.103740879 | 0.574 | 1.65 / 21.4 | element 3, asphere |
| 7 | -1.628526736 | 0.05 | air | asphere |
| 8 | 5.706526229 | 0.833 | 1.583 / 30.2 | element 4, asphere |
| 9 | -3.054497013 | 0.388 | air | asphere |
| 10 | -2.182932859 | 0.419 | 1.583 / 30.2 | element 5, asphere |
| 11 | 6.142379884 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.13 |  |
| 13 | infinity | 0.654 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -10.18743 | 5.087558E-02 | -3.931867E-02 | 4.261705E-03 | 4.853782E-03 | -7.117559E-03 | 1.446733E-03 |
| 3 | -36.60821 | -5.167502E-02 | -3.503191E-02 | 2.663119E-02 | -2.493933E-02 | 1.29304E-02 | -2.273871E-03 |
| 4 | 22.05838 | -7.536045E-02 | -1.416246E-02 | -4.037038E-02 | 8.767563E-03 | 2.982246E-02 | -1.346964E-02 |
| 5 | -6.85204 | -3.669699E-02 | -5.917379E-02 | 9.965343E-03 | 6.688493E-03 | -3.52837E-04 | -1.205367E-03 |
| 6 | -3.016346 | -1.265325E-02 | 1.232353E-02 | 6.998031E-03 | -3.850589E-03 | -7.964218E-03 | 3.547856E-03 |
| 7 | -1.169209 | 5.890609E-02 | 8.244388E-03 | 8.911492E-03 | -4.811233E-03 | -2.512882E-03 | 1.157395E-03 |
| 8 | -31.35558 | -6.61236E-02 | 3.355475E-02 | -7.261958E-03 | -5.951389E-03 | 3.438691E-03 | -6.483059E-04 |
| 9 | -0.4270897 | -2.404983E-02 | 1.687846E-02 | -4.425273E-03 | -1.356273E-04 | -3.667174E-04 | 1.281835E-04 |
| 10 | 0.1824131 | 1.123612E-02 | -6.275812E-04 | -3.430921E-04 | -5.180538E-04 | -1.881813E-04 | 1.077484E-04 |
| 11 | -23.99117 | -1.706769E-02 | -1.865036E-05 | -1.193521E-05 | 4.721293E-06 | 4.095122E-07 | -2.171827E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21089 | mm | 0.0168 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.158 | mm | 0.0413 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.435 | mm | 0.0515 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -9.214 | mm | 0.0737 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.516 | mm | 0.0281 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.696 | mm | 0.0216 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
