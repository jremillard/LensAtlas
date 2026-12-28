# Wide-angle lens, 6 elements, 3.209 mm, f/2.05

- lens: US11307388B2/embodiment-1
- source: US11307388B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.209
- f_number: 2.05
- half_field_deg: 45.51
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera optical lens including
six lenses of ++−+−+ refractive powers". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.209 mm at f/2.05, with a half field of 45.51 degrees.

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
- Half field: 45.51 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop in the patent, stop |
| 2 | 2.469 | 0.39 | 1.5445 / 55.99 | 1 in the patent, element 1, asphere |
| 3 | 2.878 | 0.031 | air | 2 in the patent, asphere |
| 4 | 2.066 | 0.391 | 1.5445 / 55.99 | 3 in the patent, element 2, asphere |
| 5 | 7.209 | 0.178 | air | 4 in the patent, asphere |
| 6 | 8.415 | 0.217 | 1.6447 / 22.48 | 5 in the patent, element 3, asphere |
| 7 | 6.762 | 0.208 | air | 6 in the patent, asphere |
| 8 | -4.932 | 0.394 | 1.5352 / 56.09 | 7 in the patent, element 4, asphere |
| 9 | -1.944 | 0.185 | air | 8 in the patent, asphere |
| 10 | -0.724 | 0.309 | 1.6713 / 19.24 | 9 in the patent, element 5, asphere |
| 11 | -1.089 | 0.03 | air | 10 in the patent, asphere |
| 12 | 1.06 | 0.865 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 1.106 | 1.082 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.1 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 7.1751 | -1.1931E-01 | -2.4098E-02 | -1.4454E-01 | 2.7367E-01 | -1.3186E+00 | 2.6117E+00 | -2.0509E+00 |
| 3 | -33.714 | -2.1811E-01 | 2.4598E-01 | -3.0871E-01 | 1.6113E-01 | 7.3156E-01 | -1.7092E+00 | 9.9377E-01 |
| 4 | -16.736 | -9.7212E-02 | 8.7609E-02 | -2.7937E-02 | -2.7568E-02 | -1.7513E-02 | -3.0004E-02 | -2.1125E-01 |
| 5 | -72.113 | -7.2592E-02 | -1.1567E-01 | -6.7315E-02 | 1.2638E-01 | -1.0955E-01 | -8.5003E-02 | 8.0683E-02 |
| 6 | 61.495 | -1.9378E-01 | -1.4075E-01 | -8.7717E-02 | 1.3013E-01 | 1.7063E-01 | -4.4246E-03 | -7.4714E-02 |
| 7 | -20.484 | -6.1314E-02 | -1.0668E-01 | 1.3419E-04 | 7.8954E-02 | 3.1045E-02 | -6.2437E-02 | 3.1964E-02 |
| 8 | -10.261 | -9.2718E-02 | 3.671E-02 | 5.8528E-03 | -4.3202E-02 | -2.0464E-02 | 7.901E-02 | -2.5824E-02 |
| 9 | 1.3578 | -1.0229E-01 | 7.4541E-02 | 2.4158E-02 | 4.5105E-03 | 8.4416E-03 | 5.5275E-03 | -8.2588E-04 |
| 10 | -4.748 | 2.997E-02 | -2.0214E-02 | 1.2898E-02 | -1.2573E-03 | -7.6608E-03 | -1.6813E-03 | 1.0785E-03 |
| 11 | -4.6938 | 5.2208E-02 | -1.1427E-02 | -1.8644E-03 | 7.6754E-05 | 1.6806E-04 | 7.8946E-05 | -2.7579E-05 |
| 12 | -5.5669 | -7.0837E-02 | 1.0121E-02 | 1.4391E-04 | -3.9467E-05 | -4.3224E-06 | -2.1141E-06 | 3.1451E-07 |
| 13 | -4.1734 | -4.0414E-02 | 7.355E-03 | -1.0009E-03 | 5.426E-05 | 3.1839E-08 | -1.1481E-07 | 4.6569E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.209 | mm | 0.0128 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 45.51 deg | 3.284 | mm | 0.0657 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
