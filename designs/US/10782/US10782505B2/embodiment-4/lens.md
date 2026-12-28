# Miniature camera lens, 6 elements, 6.26 mm, f/2.1

- lens: US10782505B2/embodiment-4
- source: US10782505B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 2.1
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.26 mm at f/2.1, with a half field of 19.7 degrees.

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
- Half field: 19.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.667 | air | stop |
| 2 | 1.898 | 0.805 | 1.545 / 56 | element 1, asphere |
| 3 | 11.331 | 0.187 | air | asphere |
| 4 | 8.128 | 0.474 | 1.545 / 56 | element 2, asphere |
| 5 | -12.641 | 0.15 | air | asphere |
| 6 | 16599.196 | 0.218 | 1.688 / 18.7 | element 3, asphere |
| 7 | 3.373 | 0.634 | air | asphere |
| 8 | 24.535 | 0.237 | 1.544 / 56 | element 4, asphere |
| 9 | 3.546 | 0.712 | air | asphere |
| 10 | 344.238 | 0.562 | 1.688 / 18.7 | element 5, asphere |
| 11 | -5.62 | 0.89 | air | asphere |
| 12 | -2.692 | 0.304 | 1.534 / 55.9 | element 6, asphere |
| 13 | -11.444 | 0.284 | air | asphere |
| 14 | infinity | 0.104 | 1.517 / 64.2 |  |
| 15 | infinity | 0.351 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3598 | 2.6355E-03 | 2.0717E-03 | -1.3302E-03 | 8.5373E-04 | -3.0793E-04 | 0 | 0 |
| 3 | -0.21398 | 3.5543E-03 | 3.7244E-03 | -8.4484E-03 | 3.0485E-03 | -2.3426E-04 | 0 | 0 |
| 4 | 0.1735 | 8.3427E-03 | -4.68E-03 | -1.1897E-02 | 1.4505E-03 | 3.6384E-03 | -9.5898E-04 | 0 |
| 5 | 27.339 | -5.4389E-02 | 1.2361E-01 | -1.3702E-01 | 7.4817E-02 | -1.9256E-02 | 1.7691E-03 | 0 |
| 6 | -61.664 | -1.6979E-01 | 4.8611E-01 | -5.4333E-01 | 3.3005E-01 | -1.0635E-01 | 1.4018E-02 | 0 |
| 7 | -37.983 | -6.6948E-04 | 2.9328E-01 | -2.5498E-01 | 1.0086E-01 | -5.4534E-03 | 0 | 0 |
| 8 | 2.2722 | -1.2411E-01 | 3.1816E-01 | -2.523E-01 | 8.8317E-02 | -2.1999E-03 | -4.226E-03 | 0 |
| 9 | -29.473 | -2.7143E-02 | 1.9384E-01 | -1.2902E-01 | 1.1766E-02 | 2.2633E-02 | -7.4942E-03 | 0 |
| 10 | 90 | -5.8933E-02 | -3.0433E-02 | 5.4557E-02 | -5.9227E-02 | 3.0387E-02 | -7.3523E-03 | 0 |
| 11 | 5.3933 | -3.6384E-02 | -2.4458E-02 | 2.8039E-02 | -2.0402E-02 | 7.3223E-03 | -1.2316E-03 | 0 |
| 12 | -8.0952 | -1.2637E-01 | 3.3102E-02 | 3.3174E-03 | -5.9293E-03 | 2.1671E-03 | -3.2079E-04 | 1.5419E-05 |
| 13 | -26.636 | -1.0602E-01 | 2.9077E-02 | -4.3725E-03 | -5.8141E-04 | 4.142E-04 | -8.3265E-05 | 6.4073E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.06 | mm | 0.0325 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.16 | mm | 0.0733 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.9 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.65 | mm | 0.0612 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.04 | mm | 0.0643 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.67 | mm | 0.0534 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The blank cells of the A16 row are lost in the patent text; surfaces 12, 13 were found from the
  sharpness of the image.
