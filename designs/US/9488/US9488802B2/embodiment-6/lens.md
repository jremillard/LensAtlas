# Miniature camera lens, 6 elements, 2.88 mm, f/2

- lens: US9488802B2/embodiment-6
- source: US9488802B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.88
- f_number: 2
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image lens system".
It has 6 elements and 13 aspheric surfaces. The focal length is 2.88 mm at f/2, with a half field of
42.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.427 | 0.334 | 1.544 / 55.9 | element 1, asphere |
| 2 | 2.766 | 0.093 | air | asphere |
| 3 | infinity | -0.008 | air | stop, asphere |
| 4 | 1.803 | 0.314 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.674 | 0.189 | air | asphere |
| 6 | 6.182 | 0.557 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.763 | 0.283 | air | asphere |
| 8 | -0.717 | 0.326 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.451 | 0.041 | air | asphere |
| 10 | 3.008 | 0.923 | 1.544 / 55.9 | element 5, asphere |
| 11 | -0.883 | 0.04 | air | asphere |
| 12 | 2.506 | 0.352 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.621 | 0.7 | air | asphere |
| 14 | infinity | 0.2 | 1.517 / 64.2 |  |
| 15 | infinity | 0.341 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -3.8085 | -3.9228E-03 | 2.3564E-01 | -4.2724E-01 | 1.1015E-01 | 6.0247E-01 | -6.0201E-01 |
| 2 | -30 | -1.3602E-01 | 4.8375E-01 | -4.9739E-01 | -5.1658E-01 | 6.6948E-01 | -3.4243E-01 |
| 3 | -18.951 | -1.4581E-01 | 2.2475E-01 | 5.1629E-01 | -1.5021E+00 | 6.6943E-01 | -3.4243E-01 |
| 4 | -9.0861 | -3.347E-01 | 8.3572E-01 | -2.0042E+00 | 1.8188E+00 | 1.4431E-02 | -1.9141E+00 |
| 5 | -1.741 | -3.5088E-01 | 8.541E-02 | 2.1743E-02 | -7.3329E-01 | 5.8596E-01 | 1.1117E-01 |
| 6 | -27.059 | -1.9191E-01 | -6.4661E-02 | -7.0699E-02 | -9.9376E-02 | -9.8247E-02 | 2.0918E-01 |
| 7 | 2.99 | -9.1534E-02 | -1.5909E-01 | 8.3937E-03 | 4.5093E-02 | 9.646E-03 | -2.4173E-02 |
| 8 | -1.3919 | 3.079E-01 | -9.2923E-01 | 1.1603E+00 | -8.8469E-01 | 5.8112E-01 | -1.8582E-01 |
| 9 | -2.0077 | 1.2895E-01 | -2.7331E-01 | 3.141E-01 | -2.5029E-01 | 1.3273E-01 | -2.7679E-02 |
| 10 | 0.021467 | -1.5511E-01 | 1.3175E-01 | -8.2269E-02 | 1.2617E-02 | -2.0471E-03 | 1.3122E-03 |
| 11 | -6.2136 | -3.879E-02 | -2.3197E-02 | 9.9599E-02 | -8.5141E-02 | 2.6521E-02 | -2.6188E-03 |
| 12 | -13.254 | -1.634E-01 | 4.1537E-02 | -5.5056E-03 | 4.9665E-04 | 1.6478E-04 | -3.4486E-05 |
| 13 | -4.3006 | -8.9174E-02 | 2.5877E-02 | -6.3285E-03 | 1.1102E-03 | -1.273E-04 | 7.0526E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 27.01 | mm | 0.216 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.03 | mm | 0.0722 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.59 | mm | 0.0287 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.68 | mm | 0.0214 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.37 | mm | 0.011 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.62 | mm | 0.013 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
