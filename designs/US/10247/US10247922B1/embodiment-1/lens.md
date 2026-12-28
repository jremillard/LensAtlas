# Miniature camera lens, 7 elements, 3.869 mm, f/2.15

- lens: US10247922B1/embodiment-1
- source: US10247922B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.869
- f_number: 2.15
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Camera optical lens". It has 7 elements and 14 aspheric
surfaces. The focal length is 3.869 mm at f/2.15, with a half field of 37.4 degrees.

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
- Half field: 37.395 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.12 | air | stop in the patent, stop |
| 2 | 1.765 | 0.245 | 1.6509 / 21.52 | 1 in the patent, element 1, asphere |
| 3 | 1.261 | 0.106 | air | 2 in the patent, asphere |
| 4 | 1.904 | 0.42 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | 14.155 | 0.06 | air | 4 in the patent, asphere |
| 6 | 5.232 | 0.481 | 1.5352 / 56.09 | 5 in the patent, element 3, asphere |
| 7 | -98.174 | 0.655 | air | 6 in the patent, asphere |
| 8 | 10.014 | 0.358 | 1.6613 / 20.37 | 7 in the patent, element 4, asphere |
| 9 | 4.619 | 0.412 | air | 8 in the patent, asphere |
| 10 | -4.286 | 0.548 | 1.8513 / 40.1 | 9 in the patent, element 5, asphere |
| 11 | -1.172 | 0.035 | air | 10 in the patent, asphere |
| 12 | -17.608 | 0.349 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 2.419 | 0.04 | air | 12 in the patent, asphere |
| 14 | 2.349 | 0.26 | 1.8211 / 24.06 | 13 in the patent, element 7, asphere |
| 15 | 1.243 | 0.761 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.6583 | -6.2146E-02 | 3.0066E-02 | -3.0214E-03 | -4.2498E-02 | 4.021E-02 | -6.051E-03 | -3.6796E-03 |
| 3 | -3.8103 | -1.5723E-02 | -1.4842E-02 | 6.6676E-03 | -6.6041E-03 | -1.5829E-02 | 1.1523E-02 | -8.2184E-04 |
| 4 | -1.8622 | -4.7256E-02 | 3.1112E-02 | 5.5521E-03 | -1.8982E-02 | 1.5795E-04 | 3.5837E-03 | -7.1588E-03 |
| 5 | 139.15 | -5.1055E-02 | 5.2092E-02 | -7.9441E-03 | 1.9001E-02 | -3.5729E-03 | -1.2522E-02 | -1.3683E-03 |
| 6 | -0.74063 | -3.5532E-02 | 2.9106E-02 | 5.8202E-03 | -9.8907E-04 | -5.1382E-04 | 8.2097E-04 | -1.1946E-03 |
| 7 | 0 | -4.441E-02 | 1.2065E-03 | -9.8456E-03 | 4.8875E-03 | 2.7625E-03 | -9.9164E-04 | 5.9633E-04 |
| 8 | -24.816 | -1.1946E-01 | 1.0207E-02 | -6.7872E-03 | 1.0738E-02 | -2.2265E-03 | 8.0799E-05 | 3.8268E-05 |
| 9 | 0.10402 | -1.0235E-01 | 1.5398E-02 | 4.1227E-05 | 8.5719E-05 | 2.2527E-05 | 2.891E-06 | 0 |
| 10 | 5.3417 | -7.6578E-04 | 2.0125E-02 | -6.2316E-03 | 2.8095E-04 | 3.1505E-05 | 1.2313E-04 | -8.3324E-05 |
| 11 | -4.799 | -5.8447E-02 | 3.3814E-02 | -3.435E-03 | -3.597E-04 | 7.7141E-06 | 2.1883E-05 | -2.9553E-06 |
| 12 | 0 | -1.5272E-02 | 1.5001E-03 | -5.173E-05 | 6.6271E-05 | -2.8596E-06 | 1.3124E-05 | -3.2146E-06 |
| 13 | -31.307 | -5.8245E-03 | -1.474E-03 | 9.8645E-05 | -6.2403E-06 | -1.3296E-05 | 4.6904E-07 | 5.2281E-08 |
| 14 | -6.841 | -2.5691E-02 | 1.3543E-03 | 2.6626E-04 | -1.2498E-05 | -4.1432E-06 | -6.0057E-07 | 8.1435E-08 |
| 15 | -5.5267 | -3.2361E-02 | 4.5021E-03 | -3.145E-04 | 7.9541E-06 | 1.5555E-06 | -7.9409E-08 | -2.566E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.869 | mm | 0.0155 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -8.329 | mm | 0.0666 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.048 | mm | 0.0324 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.265 | mm | 0.0741 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -13.199 | mm | 0.106 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.745 | mm | 0.014 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.937 | mm | 0.0315 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.573 | mm | 0.0286 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
- **Doubtful value** `f_element4` (calculated -13.3165): printed -13.199 against -13.317 from the
  table, about 1% off on a high-dispersion element, as if f was computed at another wavelength than
  the d line.
