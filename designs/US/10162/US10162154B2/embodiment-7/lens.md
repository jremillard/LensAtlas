# Miniature camera lens, 5 elements, 3.937 mm, f/1.9

- lens: US10162154B2/embodiment-7
- source: US10162154B2
- example: Embodiment 7, TABLE-US-00029 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.937
- f_number: 1.9
- half_field_deg: 45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 5 elements and 10 aspheric surfaces. The focal length is 3.937 mm at
f/1.9, with a half field of 45 degrees.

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
- Half field: 44.9998 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.01 | air | stop |
| 2 | 2.105142281 | 0.595 | 1.515 / 56.55 | element 1, asphere |
| 3 | 8.293303076 | 0 | air | asphere |
| 4 | infinity | 0.265 | air |  |
| 5 | 6.678871604 | 0.25 | 1.642 / 22.46 | element 2, asphere |
| 6 | 3.276862918 | 0.179 | air | asphere |
| 7 | 4.971221537 | 0.385 | 1.545 / 55.96 | element 3, asphere |
| 8 | 8.302621709 | 0.434 | air | asphere |
| 9 | -7.430945087 | 0.66 | 1.545 / 55.96 | element 4, asphere |
| 10 | -1.373691526 | 0.411 | air | asphere |
| 11 | 3.333627173 | 0.5 | 1.515 / 56.55 | element 5, asphere |
| 12 | 1.035513221 | 0.52 | air | asphere |
| 13 | infinity | 0.42 | 1.517 / 64.13 |  |
| 14 | infinity | 0.58 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -5.146237 | 4.430931E-02 | 1.009773E-01 | -4.727198E-01 | 9.593481E-01 | -1.097427E+00 | 6.571859E-01 | -1.65129E-01 |
| 3 | 26.49606 | -7.801653E-02 | 1.143967E-01 | -4.03103E-01 | 6.080482E-01 | -5.447861E-01 | 2.656512E-01 | -5.609757E-02 |
| 5 | -89.99811 | -7.618206E-02 | -5.09735E-02 | 1.098913E-01 | -3.16645E-01 | 3.959901E-01 | -2.099102E-01 | 4.147883E-02 |
| 6 | -41.55974 | 5.604416E-03 | -4.750163E-03 | -5.689754E-02 | 7.691366E-02 | -4.880075E-02 | 1.935634E-02 | -3.814014E-03 |
| 7 | -13.85065 | -1.370861E-01 | 2.429631E-01 | -3.802197E-01 | 4.581894E-01 | -3.397677E-01 | 1.320221E-01 | -2.014116E-02 |
| 8 | -90 | -7.240388E-02 | 1.243106E-02 | 4.447866E-02 | -1.26959E-01 | 1.431747E-01 | -7.392974E-02 | 1.475605E-02 |
| 9 | 10.64203 | 2.774526E-03 | 5.859595E-02 | -8.881139E-02 | 5.733237E-02 | -2.505705E-02 | 7.213516E-03 | -1.13112E-03 |
| 10 | -3.843838 | -6.435869E-02 | 1.073403E-01 | -7.979532E-02 | 3.587614E-02 | -1.069071E-02 | 1.991295E-03 | -1.708531E-04 |
| 11 | -89.99961 | -6.042702E-02 | 1.235991E-02 | -3.554489E-03 | 1.194961E-03 | -2.050231E-04 | 1.639984E-05 | -5.009404E-07 |
| 12 | -4.96528 | -4.73802E-02 | 1.36082E-02 | -3.283982E-03 | 5.351623E-04 | -5.7665E-05 | 3.593814E-06 | -9.449184E-08 |

| surface | A18 |
|---|---|
| 2 | 5.170213E-05 |
| 3 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.937 | mm | 0.0157 | printed | TABLE-US-00029 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.292 | mm | 0.0423 | printed | TABLE-US-00029 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.229 | mm | 0.0818 | printed | TABLE-US-00029 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 21.789 | mm | 0.174 | printed | TABLE-US-00029 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.971 | mm | 0.0238 | printed | TABLE-US-00029 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.142 | mm | 0.0251 | printed | TABLE-US-00029 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful value** `f_element2` (calculated -10.317): printed focal lengths are computed at the
  555 nm reference wavelength; the V=22.46 index is a d-line value.
