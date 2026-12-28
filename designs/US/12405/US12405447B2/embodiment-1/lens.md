# Wide-angle lens, 8 elements, 2.4 mm, f/2.05

- lens: US12405447B2/embodiment-1
- source: US12405447B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.4
- f_number: 2.05
- half_field_deg: 85.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens system, image
capturing unit and electronic device". It has 8 elements and 6 aspheric surfaces. The focal length
is 2.4 mm at f/2.05, with a half field of 85.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 85.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.6574 | 0.8 | 1.804 / 39.6 | element 1 |
| 2 | 3.2467 | 2.362 | air |  |
| 3 | -6.2966 | 0.86 | 1.544 / 56 | element 2, asphere |
| 4 | 13.8696 | 2.613 | air | asphere |
| 5 | infinity | 0.032 | air | stop |
| 6 | 10.8982 | 1.293 | 1.8 / 42.2 | element 3 |
| 7 | -6.8576 | 0.861 | air |  |
| 8 | 14.4509 | 0.977 | 1.534 / 55.9 | element 4, asphere |
| 9 | -12.7359 | 0.248 | air | asphere |
| 10 | infinity | -0.086 | air |  |
| 11 | 6.3573 | 1.738 | 1.729 / 54.7 | element 5 |
| 12 | -5.7679 | 0.005 | 1.55 / 43.9 | element 6 |
| 13 | -5.7679 | 0.6 | 1.923 / 18.9 | element 7 |
| 14 | 4.9211 | 0.277 | air |  |
| 15 | 5.2185 | 1.179 | 1.544 / 56 | element 8, asphere |
| 16 | -25.1738 | 1.5 | air | asphere |
| 17 | infinity | 0.7 | 1.516 / 64.1 |  |
| 18 | infinity | 0.832 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 1.09584 | 1.8922923E-02 | -2.8274171E-03 | 3.7208899E-04 | -3.5578309E-05 | 2.0062293E-06 | -4.4180722E-08 | -3.0286529E-10 |
| 4 | 20.0675 | 2.5704233E-02 | -8.5814373E-04 | -4.0456143E-04 | 3.5911982E-04 | -9.4293697E-05 | 1.2777705E-05 | -7.5609813E-07 |
| 8 | -52.2907 | 5.0344354E-03 | 1.0079515E-03 | -1.6094015E-04 | 2.9165429E-05 | 1.0441488E-05 | -3.997053E-06 | 4.0368928E-07 |
| 9 | 11.5381 | 3.244637E-03 | 1.0641986E-03 | 3.6014885E-04 | -2.3568404E-04 | 9.0199549E-05 | -1.6376871E-05 | 1.2399398E-06 |
| 15 | -1.55918 | -9.6140022E-03 | 6.9986538E-04 | -2.6965316E-04 | 1.5255773E-04 | -5.0625508E-05 | 8.9978888E-06 | -5.5763402E-07 |
| 16 | 59.6361 | -3.3558075E-03 | -1.0622954E-03 | 6.8942782E-04 | -2.4867892E-04 | 5.4110134E-05 | -6.4269507E-06 | 3.5576392E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.4 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.84 | mm | 0.0467 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.84 | mm | 0.0627 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.44 | mm | 0.0435 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.84 | mm | 0.103 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.41 | mm | 0.0353 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.8 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | 8.06 | mm | 0.0645 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
