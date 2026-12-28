# Miniature camera lens, 6 elements, 4.03 mm, f/1.86

- lens: US9810880B2/embodiment-7
- source: US9810880B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.03
- f_number: 1.86
- half_field_deg: 38.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.03 mm at f/1.86, with a half field of 38.5 degrees.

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
- Half field: 38.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.373 | air | stop |
| 2 | 1.696 | 0.528 | 1.544 / 55.9 | element 1, asphere |
| 3 | 5.358 | 0.11 | air | asphere |
| 4 | infinity | -0.048 | air |  |
| 5 | 3.05 | 0.24 | 1.66 / 20.4 | element 2, asphere |
| 6 | 1.932 | 0.28 | air | asphere |
| 7 | 3.72 | 0.43 | 1.544 / 55.9 | element 3, asphere |
| 8 | 7.551 | 0.345 | air | asphere |
| 9 | 2.804 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 10 | 2.808 | 0.378 | air | asphere |
| 11 | -25.34 | 0.591 | 1.544 / 55.9 | element 5, asphere |
| 12 | -1.415 | 0.24 | air | asphere |
| 13 | -12.111 | 0.351 | 1.544 / 55.9 | element 6, asphere |
| 14 | 1.273 | 0.495 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.34 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -8.7838 | 2.1398E-01 | -2.0841E-01 | 2.3213E-01 | -1.9545E-01 | 9.8339E-02 | -2.2673E-02 | 0 |
| 3 | -59.598 | -8.5799E-02 | 2.9063E-01 | -4.9417E-01 | 4.3626E-01 | -1.8745E-01 | 2.8855E-02 | 0 |
| 5 | -38.634 | -7.1594E-02 | 2.5573E-01 | -4.607E-01 | 4.2593E-01 | -1.6539E-01 | 1.5121E-02 | 0 |
| 6 | -1.6551 | -1.1325E-01 | 2.5455E-01 | -3.3853E-01 | 2.4411E-01 | -1.8819E-02 | -3.447E-02 | 0 |
| 7 | -42.273 | 7.2736E-02 | -2.0494E-01 | 4.5145E-01 | -6.4439E-01 | 4.6365E-01 | -1.2136E-01 | 0 |
| 8 | -34.517 | -8.817E-02 | 1.32E-01 | -2.5563E-01 | 2.8594E-01 | -1.9992E-01 | 6.464E-02 | 0 |
| 9 | -26.581 | -4.7039E-02 | -8.9487E-02 | 1.3536E-01 | -1.2127E-01 | 4.6343E-02 | -8.755E-03 | 0 |
| 10 | -23.885 | -2.9111E-02 | -1.1282E-01 | 1.4181E-01 | -9.8809E-02 | 3.3764E-02 | -4.0911E-03 | 0 |
| 11 | -53.118 | 5.2663E-02 | -9.1041E-02 | 1.7439E-03 | 3.7025E-02 | -2.9705E-02 | 1.0402E-02 | -1.3109E-03 |
| 12 | -6.2919 | 6.9981E-02 | -9.1373E-02 | 3.4697E-02 | 2.0574E-03 | -4.2188E-03 | 9.5847E-04 | -7.138E-05 |
| 13 | 0.39722 | -1.2946E-01 | -1.579E-02 | 5.0207E-02 | -2.0182E-02 | 3.7408E-03 | -3.4254E-04 | 1.2533E-05 |
| 14 | -7.7371 | -1.2055E-01 | 5.5911E-02 | -1.8842E-02 | 4.2012E-03 | -6.0856E-04 | 5.1923E-05 | -1.916E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.03 | mm | 0.0161 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.34 | mm | 0.0347 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.73 | mm | 0.0698 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.96 | mm | 0.104 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 101.68 | mm | 0.813 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.1 | mm | 0.051 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
