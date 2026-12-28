# Wide-angle lens, 7 elements, 2.1 mm, f/1.82

- lens: US12493168B2/embodiment-5
- source: US12493168B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.1
- f_number: 1.82
- half_field_deg: 99
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing system lens
assembly, imaging apparatus and electronic device". It has 7 elements and 8 aspheric surfaces. The
focal length is 2.1 mm at f/1.82, with a half field of 99 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 99.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.8995 | 1.05 | 1.804 / 46.6 | element 1 |
| 2 | 6.0243 | 5.053 | air |  |
| 3 | -26.3056 | 0.7 | 1.804 / 46.6 | element 2 |
| 4 | 6.7583 | 1.243 | air |  |
| 5 | 16.8868 | 2.6 | 1.904 / 31.4 | element 3 |
| 6 | -20.6908 | 0.1 | air |  |
| 7 | infinity | 9.047 | 1.847 / 23.8 |  |
| 8 | infinity | 1.226 | air |  |
| 9 | infinity | -0.477 | air | stop |
| 10 | 3.0094 | 1.168 | 1.544 / 56 | element 4, asphere |
| 11 | -6.5579 | 0.186 | air | asphere |
| 12 | 11.1172 | 0.45 | 1.66 / 20.4 | element 5, asphere |
| 13 | 2.8572 | 0.628 | air | asphere |
| 14 | infinity | 0.5 | air |  |
| 15 | 4.3789 | 1.669 | 1.592 / 60.6 | element 6, asphere |
| 16 | -333.334 | 1.7 | air | asphere |
| 17 | 8.3537 | 0.558 | 1.587 / 28.3 | element 7, asphere |
| 18 | 4.0877 | 0.3 | air | asphere |
| 19 | infinity | 0.3 | 1.517 / 64.2 |  |
| 20 | infinity | 0.267 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 10 | -0.524607 | 2.759421E-03 | 1.808033E-03 | -1.976727E-03 | 1.443476E-03 | -5.680327E-04 | 1.17111E-04 | -9.818452E-06 |
| 11 | 7.77247 | -3.444727E-03 | 2.65295E-02 | -2.273539E-02 | 1.207371E-02 | -3.906553E-03 | 7.054438E-04 | -5.417026E-05 |
| 12 | 1.98943 | -6.815394E-02 | 6.238607E-02 | -4.265255E-02 | 2.067263E-02 | -6.530466E-03 | 1.187054E-03 | -9.363331E-05 |
| 13 | 0.765711 | -7.603557E-02 | 4.778712E-02 | -2.579084E-02 | 8.823986E-03 | -7.530661E-04 | -7.985303E-04 | 3.745347E-04 |
| 15 | 0 | -7.392413E-03 | 8.156135E-04 | 1.850918E-04 | -2.354951E-04 | 9.45064E-05 | -2.063132E-05 | 2.418197E-06 |
| 16 | -99 | -6.241191E-05 | -1.208618E-03 | 1.619589E-03 | -1.064319E-03 | 4.498858E-04 | -1.286992E-04 | 2.491304E-05 |
| 17 | -33.112 | -2.059698E-02 | -8.406618E-03 | 3.102643E-03 | -1.042327E-04 | -2.217964E-04 | 7.691223E-05 | -1.281103E-05 |
| 18 | -1.61817 | -4.543971E-03 | -1.690376E-02 | 9.116519E-03 | -2.870591E-03 | 6.049058E-04 | -8.794044E-05 | 8.716687E-06 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 10 | 0 | 0 | 0 |
| 11 | 0 | 0 | 0 |
| 12 | 0 | 0 | 0 |
| 13 | -6.823472E-05 | 4.609224E-06 | 0 |
| 15 | -1.187875E-07 | 0 | 0 |
| 16 | -3.133469E-06 | 2.319328E-07 | -7.663113E-09 |
| 17 | 1.188681E-06 | -5.808027E-08 | 1.138265E-09 |
| 18 | -5.618182E-07 | 2.118139E-08 | -3.537692E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.1 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.76 | mm | 0.0941 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.63 | mm | 0.053 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.64 | mm | 0.0851 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.96 | mm | 0.0477 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 7.32 | mm | 0.0586 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -14.32 | mm | 0.115 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Image height 3.47 mm: a field angle of 90 degrees or more can not be set up as an angle.
- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, aspheric terms.
