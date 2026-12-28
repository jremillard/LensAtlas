# Wide-angle lens, 6 elements, 2.83 mm, f/2.03

- lens: US10670833B2/embodiment-5
- source: US10670833B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.83
- f_number: 2.03
- half_field_deg: 62.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
apparatus and electronic device". It has 6 elements and 8 aspheric surfaces. The focal length is
2.83 mm at f/2.03, with a half field of 62.1 degrees.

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
- Half field: 62.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.683 | 2.47 | 1.639 / 55.5 | element 1 |
| 2 | 2.801 | 2.35 | air |  |
| 3 | 22.918 | 4 | 1.834 / 37.2 | element 2 |
| 4 | -5.644 | 0.131 | air |  |
| 5 | infinity | 0.738 | air | stop |
| 6 | 6.475 | 0.47 | 1.639 / 23.5 | element 3, asphere |
| 7 | 2.343 | 0.3 | air | asphere |
| 8 | 5.134 | 1.326 | 1.534 / 55.9 | element 4, asphere |
| 9 | 9.881 | 0.039 | air | asphere |
| 10 | infinity | 0.256 | air |  |
| 11 | 2.124 | 2.544 | 1.534 / 55.9 | element 5, asphere |
| 12 | -2.331 | 0.552 | air | asphere |
| 13 | -1.054 | 0.77 | 1.639 / 23.5 | element 6, asphere |
| 14 | -1.925 | 0.6 | air | asphere |
| 15 | infinity | 0.4 | 1.517 / 64.2 |  |
| 16 | infinity | 1.059 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 6 | -16.443 | -6.0569E-02 | 1.6003E-02 | 2.8702E-04 | -3.1902E-03 | 6.4821E-04 |
| 7 | -0.37356 | -8.6654E-02 | 2.5668E-02 | -3.5565E-03 | -5.7862E-04 | 1.1955E-04 |
| 8 | -38.602 | 2.0839E-02 | -1.8697E-02 | 8.6579E-03 | -1.7691E-03 | 1.3064E-04 |
| 9 | 2.2359 | -8.8732E-02 | 3.0297E-02 | -9.656E-03 | 1.7338E-03 | -1.1291E-04 |
| 11 | -4.9629 | -2.1791E-02 | 7.9416E-03 | -2.974E-03 | 4.8207E-04 | -2.595E-05 |
| 12 | -0.39151 | 2.5579E-02 | -8.0374E-03 | 2.0204E-03 | -2.4443E-04 | 1.3797E-05 |
| 13 | -1.5615 | 2.7353E-02 | -6.501E-03 | 1.4782E-03 | -2.054E-04 | 1.1479E-05 |
| 14 | -1.0903 | 3.8142E-02 | -2.3673E-03 | -6.901E-05 | 4.896E-06 | 5.4946E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.83 | mm | 0.0113 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.14 | mm | 0.0411 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.01 | mm | 0.0481 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 18.24 | mm | 0.146 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.6 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.56 | mm | 0.0445 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
