# Miniature camera lens, 6 elements, 8.61 mm, f/2.06

- lens: US10310223B2/embodiment-4
- source: US10310223B2
- example: Embodiment 4, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.61
- f_number: 2.06
- half_field_deg: 18
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.61 mm at f/2.06, with a half field of 18 degrees.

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
- Half field: 18.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.703 | air | stop |
| 2 | 3.395 | 2.3 | 1.544 / 55.9 | element 1, asphere |
| 3 | 80.347 | 0.34 | air | asphere |
| 4 | 46.512 | 0.459 | 1.544 / 55.9 | element 2, asphere |
| 5 | -7.885 | 0.1 | air | asphere |
| 6 | 6.77 | 0.616 | 1.66 / 20.4 | element 3, asphere |
| 7 | 2.045 | 0.627 | air | asphere |
| 8 | 69.706 | 2.6 | 1.639 / 23.3 | element 4, asphere |
| 9 | -16.624 | 0.06 | air | asphere |
| 10 | 13.914 | 1.06 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.635 | 0.088 | air | asphere |
| 12 | 2.676 | 0.581 | 1.515 / 56.5 | element 6, asphere |
| 13 | 2.765 | 0.5 | air | asphere |
| 14 | infinity | 0.25 | 1.517 / 64.2 |  |
| 15 | infinity | 0.712 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.046989 | -1.9272E-04 | 5.078E-05 | -1.7062E-05 | 3.0222E-06 | -3.7389E-07 | 0 | 0 |
| 3 | -90 | -5.1585E-03 | 4.104E-03 | -1.4531E-03 | 3.1167E-04 | -2.985E-05 | 0 | 0 |
| 4 | 90 | -1.3431E-02 | 1.6429E-02 | -8.3945E-03 | 2.5639E-03 | -3.6479E-04 | 1.9873E-05 | 0 |
| 5 | -23.427 | 1.9E-02 | -7.8883E-03 | 2.4296E-03 | -9.6718E-04 | 3.9084E-04 | -5.0488E-05 | 0 |
| 6 | -55.637 | 1.4854E-02 | -2.3171E-02 | 9.8004E-03 | -3.2311E-03 | 7.7916E-04 | -8.6036E-05 | 0 |
| 7 | -1.1073 | -2.6999E-02 | 7.734E-03 | -2.9567E-03 | 8.8252E-04 | -9.8879E-05 | 0 | 0 |
| 8 | 65.344 | 5.6613E-03 | 2.1365E-03 | -4.9661E-04 | -3.7982E-05 | 1.8855E-05 | 0 | 0 |
| 9 | -17.24 | -3.8398E-02 | 3.3502E-02 | -1.6261E-02 | 4.6229E-03 | -7.8719E-04 | 7.3904E-05 | -2.8373E-06 |
| 10 | 22.123 | -4.0049E-02 | 2.6663E-02 | -1.1134E-02 | 2.2282E-03 | -2.4267E-04 | 1.3002E-05 | -7.3115E-08 |
| 11 | -11.969 | -2.9595E-02 | 1.5153E-02 | -2.359E-03 | -2.8799E-04 | 1.388E-04 | -1.6931E-05 | 7.1414E-07 |
| 12 | -3.8857 | -8.4729E-02 | 3.2236E-02 | -7.0223E-03 | 9.3553E-04 | -7.1733E-05 | 2.9228E-06 | -5.773E-08 |
| 13 | -4.3803 | -5.3584E-02 | 1.4781E-02 | -3.2426E-03 | 4.2088E-04 | -3.0191E-05 | 2.0335E-06 | -1.1026E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.61 | mm | 0.0344 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.45 | mm | 0.0516 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.44 | mm | 0.0995 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.68 | mm | 0.0374 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 21.26 | mm | 0.17 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -18.24 | mm | 0.146 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 50.35 | mm | 0.403 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
