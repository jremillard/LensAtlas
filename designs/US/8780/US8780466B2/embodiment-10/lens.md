# Miniature camera lens, 5 elements, 1.99 mm, f/2.4

- lens: US8780466B2/embodiment-10
- source: US8780466B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.99
- f_number: 2.4
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical image capturing
system". It has 5 elements and 10 aspheric surfaces. The focal length is 1.99 mm at f/2.4, with a
half field of 37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.041 | air | stop |
| 2 | 1.357 | 0.329 | 1.53 / 55.8 | element 1, asphere |
| 3 | 7.712 | 0.082 | air | asphere |
| 4 | -81.593 | 0.225 | 1.614 / 25.6 | element 2, asphere |
| 5 | -62.893 | 0.097 | air | asphere |
| 6 | -2.999 | 0.404 | 1.53 / 55.8 | element 3, asphere |
| 7 | -0.762 | 0.14 | air | asphere |
| 8 | -0.441 | 0.24 | 1.632 / 23.4 | element 4, asphere |
| 9 | -0.792 | 0.03 | air | asphere |
| 10 | 0.495 | 0.285 | 1.53 / 55.8 | element 5, asphere |
| 11 | 0.468 | 0.5 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.359 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.6424 | -5.6044E-02 | -2.2716E-01 | -2.4735E+00 | 8.6623E+00 | -1.4737E+01 | -1.4416E+01 | 0 |
| 3 | -7.6158 | -9.7675E-01 | -2.344E-02 | 9.038E-01 | -7.6015E+00 | 6.7914E+00 | 4.3804E+01 | 0 |
| 4 | -90 | -1.123E+00 | -5.5325E-01 | 3.0109E+00 | -2.8416E+00 | 8.8229E+00 | -8.6573E-01 | 0 |
| 5 | 20 | -5.1936E-01 | 6.8929E-02 | -1.5402E-01 | -1.6356E+00 | -2.8329E+00 | 1.152E+00 | 0 |
| 6 | 15.411 | -1.9372E-01 | -2.4881E-01 | 1.6647E-01 | 5.0346E-01 | 4.4512E-01 | -2.7363E+00 | -1.7344E+00 |
| 7 | -0.20319 | -8.6453E-02 | 5.0158E-01 | -6.1716E-01 | 1.5028E+00 | 4.7969E+00 | -3.2723E-01 | 0 |
| 8 | -3.5053 | -3.8858E-01 | -4.7131E-01 | 1.9316E+00 | -8.452E-01 | 1.7802E+00 | 2.5411E+00 | -4.5935E+00 |
| 9 | -0.85542 | 6.4628E-01 | -8.9112E-01 | 2.95E-01 | 7.7253E-01 | 2.2272E-01 | -1.4359E-01 | 8.2825E-02 |
| 10 | -3.4917 | -4.3961E-01 | 5.6183E-02 | -1.4232E-01 | 1.4094E-02 | 1.1582E-01 | 1.6694E-01 | -1.3766E-01 |
| 11 | -2.6038 | -3.9212E-01 | 1.9051E-01 | -5.9361E-02 | -1.945E-03 | -1.7536E-03 | 3.5573E-03 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.99 | mm | 0.00796 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.05 | mm | 0.0244 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 444.77 | mm | 3.56 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.14 | mm | 0.0171 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.12 | mm | 0.049 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
