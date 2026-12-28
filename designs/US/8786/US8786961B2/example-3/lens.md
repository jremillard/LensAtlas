# Miniature camera lens, 6 elements, 4.67 mm, f/2

- lens: US8786961B2/example-3
- source: US8786961B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.67
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Konica Minolta Advanced Layers, Inc. from the patent "Image pickup lens".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.67 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air |  |
| 2 | 3.111 | 0.71 | 1.5447 / 56.2 | element 1, asphere |
| 3 | 1690.558 | 0 | air | asphere |
| 4 | infinity | 0.12 | air | stop |
| 5 | 2.938 | 0.3 | 1.632 / 23.4 | element 2, asphere |
| 6 | 1.995 | 0.55 | air | asphere |
| 7 | 9.199 | 0.3 | 1.632 / 23.4 | element 3, asphere |
| 8 | 2.779 | 0.05 | air | asphere |
| 9 | 2.277 | 0.83 | 1.5447 / 56.2 | element 4, asphere |
| 10 | 5.061 | 0.34 | air | asphere |
| 11 | 19.273 | 1.29 | 1.5447 / 56.2 | element 5, asphere |
| 12 | -1.205 | 0.23 | air | asphere |
| 13 | 7.65 | 0.5 | 1.5447 / 56.2 | element 6, asphere |
| 14 | 1.029 | 0.9 | air | asphere |
| 15 | infinity | 0.15 | 1.5163 / 64.1 |  |
| 16 | infinity | 0.506956 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.5527 | -3.9988E-05 | -1.2388E-05 | -3.4779E-03 | 2.2907E-03 | -9.2168E-04 | 0 | 0 |
| 3 | -50 | -3.266E-02 | 4.7584E-02 | -4.6232E-02 | 2.0627E-02 | -4.2392E-03 | 0 | 0 |
| 5 | -15.669 | -1.9361E-02 | 3.2629E-02 | -2.7174E-02 | 9.55E-03 | -1.7348E-03 | 0 | 0 |
| 6 | -5.9448 | -1.8891E-03 | 7.2199E-03 | -5.7825E-03 | 3.6422E-05 | -4.0598E-04 | 0 | 0 |
| 7 | 14.616 | -4.589E-02 | 6.3222E-04 | -8.222E-03 | 2.0807E-04 | 5.1658E-04 | 0 | 0 |
| 8 | -46.423 | -1.36E-02 | -7.0241E-03 | 1.1429E-03 | -1.184E-03 | 5.6765E-04 | 0 | 0 |
| 9 | -29.243 | -1.5318E-02 | 4.8632E-03 | -4.1812E-05 | -1.2868E-04 | 3.2209E-06 | 0 | 0 |
| 10 | -50 | -2.5839E-02 | -2.8947E-04 | -1.5505E-04 | 2.4614E-05 | 1.5486E-05 | 0 | 0 |
| 11 | 49.127 | -2.6044E-02 | 1.8311E-03 | -7.3738E-05 | 3.6435E-05 | 2.266E-06 | 0 | 0 |
| 12 | -4.3517 | -4.1554E-02 | 1.6849E-02 | -6.346E-03 | 1.9951E-03 | -2.2696E-04 | -7.6649E-06 | 2.0251E-06 |
| 13 | -21.085 | -6.339E-02 | 1.5213E-02 | -1.7751E-03 | -8.05E-06 | 2.79E-05 | -2.2696E-06 | 0 |
| 14 | -4.6057 | -3.8373E-02 | 1.0214E-02 | -1.858E-03 | 1.9349E-04 | -1.0431E-05 | 2.1719E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.67 | mm | 0.0187 | printed | TABLE-US-00003 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Image height 3.564 mm: no field angle is given for it.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: F-number, image
  height.
