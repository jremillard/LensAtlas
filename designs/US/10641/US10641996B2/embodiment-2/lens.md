# Miniature camera lens, 6 elements, 4.179 mm, f/1.82

- lens: US10641996B2/embodiment-2
- source: US10641996B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.179
- f_number: 1.82
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Acoustic Technologies (Shenzhen) Co., Ltd. from the patent "Camera
optical lens". It has 6 elements and 12 aspheric surfaces. The focal length is 4.179 mm at f/1.82,
with a half field of 37.7 degrees.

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
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4 | air | stop in the patent, stop |
| 2 | 1.68662 | 0.562 | 1.5441 / 56.04 | 1 in the patent, element 1, asphere |
| 3 | 5.00226 | 0.046 | air | 2 in the patent, asphere |
| 4 | 4.3243 | 0.226 | 1.6614 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 2.53903 | 0.279 | air | 4 in the patent, asphere |
| 6 | 3.06567 | 0.393 | 1.5441 / 56.04 | 5 in the patent, element 3, asphere |
| 7 | 6.68294 | 0.458 | air | 6 in the patent, asphere |
| 8 | 5.41132 | 0.293 | 1.6398 / 23.27 | 7 in the patent, element 4, asphere |
| 9 | 4.67508 | 0.356 | air | 8 in the patent, asphere |
| 10 | 6.75979 | 0.589 | 1.5441 / 56.04 | 9 in the patent, element 5, asphere |
| 11 | -4.50657 | 0.23 | air | 10 in the patent, asphere |
| 12 | 10.02818 | 0.411 | 1.5441 / 56.04 | 11 in the patent, element 6, asphere |
| 13 | 1.42731 | 0.35 | air | 12 in the patent, asphere |
| 14 | infinity | 0.3 | 1.5168 / 64.17 | 13 in the patent |
| 15 | infinity | 0.377 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.018622 | -8.9916E-03 | 2.6716E-02 | -7.767E-02 | 9.4983E-02 | -6.6268E-02 | 1.9326E-02 | -2.3477E-03 |
| 3 | -1.5152 | -1.1791E-01 | 2.7331E-01 | -4.0282E-01 | 2.9148E-01 | -9.4978E-02 | 4.6819E-03 | 2.022E-03 |
| 4 | -1.877 | -1.776E-01 | 4.2258E-01 | -5.5801E-01 | 3.913E-01 | -1.0142E-01 | -1.3468E-02 | 7.507E-03 |
| 5 | 0.18088 | -1.1748E-01 | 3.193E-01 | -4.6111E-01 | 4.3581E-01 | -2.5493E-01 | 1.0989E-01 | -2.8935E-02 |
| 6 | 0.22705 | -6.3146E-02 | 3.8893E-02 | 3.5544E-02 | -2.8003E-01 | 4.5703E-01 | -3.2642E-01 | 8.986E-02 |
| 7 | -13.068 | -5.9907E-02 | 7.2847E-03 | 8.6036E-02 | -3.2413E-01 | 4.1813E-01 | -2.611E-01 | 6.5698E-02 |
| 8 | 0.47347 | -1.4389E-01 | 7.508E-03 | 1.5522E-01 | -3.5328E-01 | 3.3406E-01 | -1.6506E-01 | 3.1936E-02 |
| 9 | 1.4876 | -1.6692E-01 | 7.6734E-02 | -4.0102E-02 | 1.1374E-02 | -7.7899E-03 | 6.0219E-03 | -1.1745E-03 |
| 10 | 2.6135 | -3.7496E-03 | -4.4209E-02 | -9.6328E-03 | 2.6575E-02 | -2.287E-02 | 6.6676E-03 | 4.3161E-04 |
| 11 | -35.687 | 5.6222E-02 | -4.3414E-02 | 2.6362E-02 | -2.1754E-02 | 1.0857E-02 | -3.0672E-03 | 5.1465E-04 |
| 12 | -3.1194 | -3.0593E-01 | 1.9828E-01 | -7.7618E-02 | 2.1679E-02 | -4.5053E-03 | 7.1941E-04 | -8.7632E-05 |
| 13 | -7.6463 | -1.4911E-01 | 8.4572E-02 | -3.3102E-02 | 7.5207E-03 | -7.9087E-04 | -1.7774E-05 | 1.3221E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -3.9526E-04 | 3.3278E-05 |
| 11 | -4.9438E-05 | 2.1043E-06 |
| 12 | 7.1665E-06 | -2.7824E-07 |
| 13 | -1.2144E-06 | 3.7065E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.179 | mm | 0.0167 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.413 | mm | 0.0353 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.792 | mm | 0.0783 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.026 | mm | 0.0802 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -63.578 | mm | 0.509 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.063 | mm | 0.0405 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.111 | mm | 0.0249 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.7 deg | 3.3 | mm | 0.066 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
