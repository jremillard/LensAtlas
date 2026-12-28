# Miniature camera lens, 5 elements, 5.05 mm, f/2.63

- lens: US10437017B2/embodiment-1
- source: US10437017B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.05
- f_number: 2.63
- half_field_deg: 26.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Photographing optical lens
system, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 5.05 mm at f/2.63, with a half field of 26.9 degrees.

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
- Half field: 26.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.393 | air | stop |
| 2 | 1.387 | 0.71 | 1.544 / 56 | element 1, asphere |
| 3 | 15.864 | 0.208 | air | asphere |
| 4 | -8.29 | 0.258 | 1.639 / 23.3 | element 2, asphere |
| 5 | 3.708 | 0.373 | air | asphere |
| 6 | 14.237 | 0.304 | 1.66 / 20.4 | element 3, asphere |
| 7 | 205.211 | 0.913 | air | asphere |
| 8 | 2.311 | 0.328 | 1.534 / 55.9 | element 4, asphere |
| 9 | 1.572 | 0.33 | air | asphere |
| 10 | 10.411 | 0.707 | 1.671 / 19.5 | element 5, asphere |
| 11 | 9.002 | 0.3 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.361 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.20155 | 1.012E-02 | 8.6683E-03 | 1.2226E-02 | -1.2597E-02 | 1.3184E-02 | 0 | 0 |
| 3 | 90 | -1.7389E-02 | 1.1744E-01 | -1.8666E-01 | 1.9918E-01 | -9.732E-02 | 0 | 0 |
| 4 | -34.906 | -1.5229E-02 | 2.9039E-01 | -4.8597E-01 | 4.1104E-01 | -1.8914E-01 | 0 | 0 |
| 5 | -25.16 | 4.8823E-02 | 4.5622E-01 | -1.071E+00 | 2.0249E+00 | -2.1921E+00 | 1.0177E+00 | 0 |
| 6 | -99 | -1.9385E-01 | 2.8412E-01 | -3.3355E-01 | 5.398E-01 | -4.7872E-01 | 1.4821E-01 | 0 |
| 7 | 90 | -1.6187E-01 | 2.4076E-01 | -2.7962E-01 | 3.9112E-01 | -2.7712E-01 | 6.7885E-02 | 0 |
| 8 | -0.92609 | -2.7781E-01 | 1.1944E-01 | -9.3967E-02 | 6.785E-02 | -2.5688E-02 | 4.7551E-03 | -3.4164E-04 |
| 9 | -6.0998 | -1.2379E-01 | 2.1215E-02 | 2.6183E-03 | -4.7321E-03 | 2.3385E-03 | -5.6845E-04 | 5.0007E-05 |
| 10 | -7.5834 | -7.014E-02 | 3.8012E-02 | -1.3302E-02 | 2.4302E-03 | -1.8113E-04 | -3.7519E-06 | -3.725E-07 |
| 11 | 12.959 | -6.6193E-02 | 1.5401E-02 | 2.506E-03 | -2.7694E-03 | 7.1218E-04 | -8.1892E-05 | 3.4881E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.05 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.98 | mm | 0.0318 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 23.17 | mm | 0.185 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.89 | mm | 0.0871 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -124.11 | mm | 0.993 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
