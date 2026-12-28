# Infrared lens, 6 elements, 1.33 mm, f/1.41

- lens: US10509202B2/embodiment-10
- source: US10509202B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: infrared lens
- elements: 6
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 1
- object: infinity
- focal_length_mm: 1.33
- f_number: 1.41
- half_field_deg: 72
- wavelength_um: 0.865
- reading: program

## Description

An infrared lens by LARGAN Precision Co., Ltd. from the patent "Optical imaging lens system, image
capturing unit and electronic device". It has 6 elements and 10 aspheric surfaces. The focal length
is 1.33 mm at f/1.41, with a half field of 72 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.865 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 72.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 8.052 | 1.109 | 1.79 / 46.5 | element 1 |
| 2 | 2.629 | 1.987 | air |  |
| 3 | -17.668 | 0.399 | 1.536 / 55.9 | element 2, asphere |
| 4 | 2.088 | 0.976 | air | asphere |
| 5 | 2.65 | 0.674 | 1.637 / 20.4 | element 3, asphere |
| 6 | 30.544 | 1.244 | air | asphere |
| 7 | -1.496 | 0.565 | 1.536 / 55.9 | element 4, asphere |
| 8 | -1.955 | 0.28 | air | asphere |
| 9 | infinity | -0.195 | air | stop |
| 10 | 2.57 | 0.836 | 1.619 / 23.5 | element 5, asphere |
| 11 | -5.504 | 2.171 | air | asphere |
| 12 | 3.551 | 0.844 | 1.619 / 23.3 | element 6, asphere |
| 13 | 7.388 | 0.3 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.305 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 39.508 | -2.139E-02 | 1.7982E-02 | -5.2783E-03 | 8.1729E-04 | -6.2403E-05 | 1.2608E-06 | 0 |
| 4 | -1.8763 | -5.6588E-02 | 2.5847E-02 | -1.8987E-03 | -1.7046E-03 | 5.2262E-04 | -4.6194E-05 | 0 |
| 5 | -3.8653 | -1.9313E-02 | -1.1851E-02 | 2.5041E-03 | -5.2434E-04 | 5.4108E-04 | -8.5853E-05 | 0 |
| 6 | -90 | -9.3781E-03 | -1.0618E-02 | 3.2843E-03 | 5.7297E-05 | 3.9484E-05 | 0 | 0 |
| 7 | -0.52982 | 1.1223E-01 | -1.0056E-01 | 7.196E-02 | -3.6616E-02 | 1.082E-02 | -1.2262E-03 | 0 |
| 8 | -1.7964 | -1.0231E-02 | -1.8066E-02 | 1.3013E-02 | -5.2913E-03 | 1.0604E-03 | -1.395E-05 | 0 |
| 10 | -2.8447 | -4.481E-02 | 2.0607E-02 | -9.5612E-03 | 2.9178E-03 | -6.3772E-04 | 1.644E-04 | 0 |
| 11 | 3.8365 | -1.5883E-02 | 3.8481E-03 | -4.3133E-03 | 3.1378E-03 | -1.2611E-03 | 2.7091E-04 | 0 |
| 12 | -5.5703 | -1.7382E-02 | -2.1666E-02 | 8.2461E-03 | -5.2766E-03 | 2.8984E-03 | -7.2179E-04 | 6.5382E-05 |
| 13 | -18.173 | -9.1409E-03 | -3.3443E-02 | -1.5656E-03 | 9.6766E-03 | -3.7088E-03 | 5.6197E-04 | -3.0328E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.33 | mm | 0.006 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.43 | mm | 0.0434 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.46 | mm | 0.0277 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.52 | mm | 0.0362 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.86 | mm | 0.167 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 10.19 | mm | 0.0815 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
