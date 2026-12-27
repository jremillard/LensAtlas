# Miniature camera lens, 8 elements, 3.11 mm

- lens: US10627607B2/embodiment-6
- source: US10627607B2
- example: Embodiment 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.11
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electronics Co., Ltd. from the patent "Optical lens assembly and
electronic apparatus including the same". It has 8 elements and 12 aspheric surfaces. The focal
length is 3.11 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 14.809 | 2.391 | 1.8042 / 46.5 | element 1 |
| 2 | 4.801 | 2.009 | air |  |
| 3 | -87.269 | 1.735 | 1.5441 / 56.09 | element 2, asphere |
| 4 | 5.106 | 1.159 | air | asphere |
| 5 | 6.017 | 2.19 | 1.741 / 52.6 | element 3 |
| 6 | -11.426 | 1.251 | air |  |
| 7 | 3.226 | 1.528 | 1.5441 / 56.09 | element 4, asphere |
| 8 | 8.088 | 0.13 | air | asphere |
| 9 | infinity | 0.107 | air | stop in the patent, stop |
| 10 | 7.733 | 0.728 | 1.5441 / 56.09 | element 5, asphere |
| 11 | -2.576 | 0.05 | air | asphere |
| 12 | -2.68 | 0.348 | 1.65038 / 21.52 | element 6, asphere |
| 13 | 57.409 | 0.306 | air | asphere |
| 14 | 10.337 | 1.27 | 1.5348 / 55.71 | element 7, asphere |
| 15 | -3.876 | 0.064 | air | asphere |
| 16 | 8.472 | 0.696 | 1.5348 / 55.71 | element 8, asphere |
| 17 | 1.748 | 0.4 | air | asphere |
| 18 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 19 | infinity | 0.565 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | -1 | 6.2951E-03 | -3.7676E-04 | 1.3023E-05 | -3.3368E-07 | 5.1578E-09 |
| 4 | -0.5384 | 9.5937E-03 | -3.8143E-05 | -8.1462E-05 | 6.0332E-06 | -1.4271E-07 |
| 7 | 0 | -3.6287E-03 | -1.7282E-03 | -2.4939E-04 | 0 | 0 |
| 8 | 12.1635 | -4.9529E-02 | -9.3333E-03 | 1.1078E-03 | 1.4698E-02 | 0 |
| 10 | -24.8165 | -4.3184E-02 | -1.8757E-02 | -4.6832E-03 | 2.7093E-02 | 0 |
| 11 | 3.1376 | -9.3208E-03 | -4.8642E-02 | 1.8585E-02 | 1.6812E-02 | 0 |
| 12 | 0 | -2.2433E-02 | -5.2885E-02 | 4.9619E-02 | -2.4529E-02 | 0 |
| 13 | 0 | -2.2531E-02 | 1.7827E-02 | -4.8723E-03 | 0 | 0 |
| 14 | 2.5926 | -1.7835E-02 | -9.4924E-03 | 2.6271E-03 | 0 | 0 |
| 15 | -50 | 3.0216E-03 | -1.1901E-02 | 2.1532E-03 | -1.3132E-04 | 0 |
| 16 | 0 | -6.336E-02 | 1.3607E-03 | 2.1444E-03 | -2.7966E-04 | 0 |
| 17 | -8.5736 | -2.9837E-02 | 3.5235E-03 | -2.1992E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.11 | mm | 0.0124 | printed | TABLE-US-00011 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -9.89 | mm | 0.0791 | printed | TABLE-US-00011 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -25.67 | mm | 0.205 | printed | TABLE-US-00011 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.62 | mm | 0.045 | printed | TABLE-US-00011 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 8.88 | mm | 0.071 | printed | TABLE-US-00011 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 3.64 | mm | 0.0291 | printed | TABLE-US-00011 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.93 | mm | 0.0314 | printed | TABLE-US-00011 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 5.44 | mm | 0.0435 | printed | TABLE-US-00011 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -4.27 | mm | 0.0342 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 33.69 | mm | 0.135 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -8.8073), `bf` (calculated 1.26225). The patent means something else, or the number was misread.
