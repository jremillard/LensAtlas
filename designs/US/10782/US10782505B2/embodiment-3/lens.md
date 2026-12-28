# Miniature camera lens, 6 elements, 6.26 mm, f/2.06

- lens: US10782505B2/embodiment-3
- source: US10782505B2
- example: Embodiment 3, TABLE-US-00008 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.26
- f_number: 2.06
- half_field_deg: 19.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 6.26 mm at f/2.06, with a half field of 19.7 degrees.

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
| 1 | infinity | -0.692 | air | stop |
| 2 | 1.875 | 0.932 | 1.545 / 56 | element 1, asphere |
| 3 | -234.52 | 0.312 | air | asphere |
| 4 | -44.78 | 0.302 | 1.545 / 56 | element 2, asphere |
| 5 | -10.452 | 0.049 | air | asphere |
| 6 | -52.949 | 0.228 | 1.688 / 18.7 | element 3, asphere |
| 7 | 3.843 | 0.622 | air | asphere |
| 8 | 20.66 | 0.237 | 1.544 / 56 | element 4, asphere |
| 9 | 4.564 | 0.74 | air | asphere |
| 10 | -7.918 | 0.563 | 1.688 / 18.7 | element 5, asphere |
| 11 | -3.138 | 0.559 | air | asphere |
| 12 | -4.169 | 0.284 | 1.544 / 56 | element 6, asphere |
| 13 | 11.52 | 0.284 | air | asphere |
| 14 | infinity | 0.104 | 1.517 / 64.2 |  |
| 15 | infinity | 0.697 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.38099 | 2.4961E-03 | 3.6462E-03 | -4.1635E-03 | 2.6825E-03 | -7.4082E-04 | 0 | 0 |
| 3 | -0.21398 | 3.3599E-03 | -4.9836E-04 | -9.454E-04 | -3.491E-04 | 1.5053E-04 | 0 | 0 |
| 4 | 0.17346 | 1.5969E-02 | -1.2591E-02 | -1.2308E-02 | 1.9833E-03 | 6.4492E-03 | -2.217E-03 | 0 |
| 5 | 37.038 | -1.1135E-01 | 3.1899E-01 | -4.151E-01 | 2.7154E-01 | -8.7701E-02 | 1.0937E-02 | 0 |
| 6 | -61.721 | -1.6947E-01 | 4.8947E-01 | -5.3938E-01 | 3.2208E-01 | -1.0207E-01 | 1.2878E-02 | 0 |
| 7 | -40.767 | 3.5013E-02 | 1.498E-01 | -6.8981E-02 | 4.6495E-04 | 1.2505E-02 | 0 | 0 |
| 8 | 2.2722 | -3.6305E-02 | 6.8713E-02 | 3.6579E-02 | -5.9897E-02 | 2.5742E-02 | -4.2318E-03 | 0 |
| 9 | -27.473 | 2.5954E-02 | 2.2282E-02 | 3.9623E-02 | -3.5251E-02 | 1.0669E-02 | -1.6599E-03 | 0 |
| 10 | 16.199 | -8.982E-03 | -6.5438E-02 | 4.2647E-02 | -3.1728E-02 | 1.0735E-02 | -1.8866E-03 | 0 |
| 11 | 1.7739 | 2.0933E-02 | -5.9852E-02 | 3.4404E-02 | -1.6288E-02 | 4.1795E-03 | -5.3398E-04 | 0 |
| 12 | -8.0952 | -8.301E-02 | -3.0989E-03 | 2.7986E-02 | -1.8011E-02 | 6.0059E-03 | -1.0268E-03 | 7.0218E-05 |
| 13 | -26.636 | -1.142E-01 | 4.1967E-02 | -1.1797E-02 | 2.5825E-03 | -6.2698E-04 | 1.1416E-04 | -9.3984E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.26 | mm | 0.025 | printed | TABLE-US-00008 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.42 | mm | 0.0274 | printed | TABLE-US-00008 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 24.96 | mm | 0.2 | printed | TABLE-US-00008 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.2 | mm | 0.051 | printed | TABLE-US-00008 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.82 | mm | 0.0866 | printed | TABLE-US-00008 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.21 | mm | 0.0577 | printed | TABLE-US-00008 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.59 | mm | 0.0447 | printed | TABLE-US-00008 or the text next to it |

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
