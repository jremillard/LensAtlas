# Camera lens, 4 elements, 6.22 mm

- lens: US9335523B2/example-5
- source: US9335523B2
- example: Example 5, TABLE-US-00005 in text.md
- type: camera lens
- elements: 4
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.22
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 4
elements. The focal length is 6.22 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.2793 | 2.18 | 1.516330 / 64.1 | element 1 |
| 2 | 3.8297 | 2.43 | air |  |
| 3 | 14.8307 | 6.5 | 1.622992 / 58.2 | element 2 |
| 4 | -6.9328 | 2.5 | air |  |
| 5 | infinity | 0.5 | air | stop |
| 6 | 15.6127 | 3.4 | 1.622992 / 58.2 | element 3 |
| 7 | -5.2992 | 1.54 | 1.808095 / 22.8 | element 4 |
| 8 | -14.0503 | 7.47 | air |  |
| 9 | infinity | 2.41 | 1.516330 / 64.1 | filter or cover glass |
| 10 | infinity | -0.00975 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.22 | mm | 0.656 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The focal length of 6.22 mm is not printed; it follows from three conditions of Table 6 (the focal
  length of the first lens, a space and a thickness, each divided by it). The image lies on the back
  of the cover glass within 0.01 mm.
