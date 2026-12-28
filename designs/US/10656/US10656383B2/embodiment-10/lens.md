# Wide-angle lens, 6 elements, 2.72 mm, f/1.86

- lens: US10656383B2/embodiment-10
- source: US10656383B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.72
- f_number: 1.86
- half_field_deg: 49.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing system, image
capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 2.72 mm at f/1.86, with a half field of 49.9 degrees.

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
- Half field: 49.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.283 | 0.368 | 1.545 / 56.1 | element 1, asphere |
| 2 | -2.279 | 0.039 | air | asphere |
| 3 | 1.453 | 0.281 | 1.639 / 23.3 | element 2, asphere |
| 4 | 1.202 | 0.233 | air | asphere |
| 5 | infinity | 0.11 | air | stop |
| 6 | 4.893 | 0.605 | 1.544 / 56 | element 3, asphere |
| 7 | -2.096 | -0.166 | air | asphere |
| 8 | infinity | 0.39 | air |  |
| 9 | -2.147 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 10 | -9.819 | 0.276 | air | asphere |
| 11 | -3.297 | 0.65 | 1.544 / 56 | element 5, asphere |
| 12 | -0.577 | 0.03 | air | asphere |
| 13 | 2.635 | 0.34 | 1.544 / 56 | element 6, asphere |
| 14 | 0.546 | 0.6 | air | asphere |
| 15 | infinity | 0.21 | 1.517 / 64.2 |  |
| 16 | infinity | 0.616 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -40.619 | 1.2686E-01 | -7.5206E-02 | 4.1736E-02 | -1.2744E-02 | 1.8403E-03 | -8.7912E-05 | 0 |
| 2 | -57.763 | 1.6574E-01 | -1.7773E-01 | 1.821E-01 | -1.1075E-01 | 3.3361E-02 | -3.8678E-03 | 0 |
| 3 | -1.0557 | 1.411E-01 | -8.6294E-01 | 1.8594E+00 | -2.4551E+00 | 1.6801E+00 | -4.456E-01 | 0 |
| 4 | -3.2948 | -1.8771E-01 | 1.3353E+00 | -5.8925E+00 | 1.6006E+01 | -2.3521E+01 | 1.4618E+01 | 0 |
| 6 | 8.3268 | -1.2043E-02 | -1.2088E-01 | 4.5203E-01 | -1.098E+00 | 9.4111E-01 | -6.0655E-02 | 0 |
| 7 | -0.0017273 | -2.1747E-01 | 5.2296E-02 | 2.2051E-01 | -1.3956E+00 | 3.1702E+00 | -3.686E+00 | 1.7718E+00 |
| 9 | 1.9284 | -5.4828E-01 | 7.1024E-01 | -1.2502E+00 | 3.373E+00 | -5.9399E+00 | 5.5659E+00 | -2.0181E+00 |
| 10 | 59.737 | -4.4759E-01 | 7.0064E-01 | -1.0311E+00 | 1.5512E+00 | -1.6916E+00 | 1.0144E+00 | -2.381E-01 |
| 11 | 3.4169 | -1.3594E-01 | 1.4882E-01 | -2.6927E-01 | 5.8391E-01 | -6.2753E-01 | 3.1384E-01 | -5.9291E-02 |
| 12 | -4.4313 | -4.0465E-01 | 6.791E-01 | -9.4252E-01 | 8.6832E-01 | -4.3065E-01 | 1.0642E-01 | -1.0441E-02 |
| 13 | -4.1982 | -1.5162E-01 | 7.2767E-02 | -3.196E-02 | 1.0625E-02 | -2.096E-03 | 2.1703E-04 | -9.1577E-06 |
| 14 | -5.2896 | -8.5666E-02 | 3.4476E-02 | -1.1979E-02 | 2.7253E-03 | -3.7192E-04 | 2.7234E-05 | -8.0664E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.72 | mm | 0.0109 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.1 | mm | 0.0968 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -19.35 | mm | 0.155 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.78 | mm | 0.0222 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.23 | mm | 0.0338 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.19 | mm | 0.00952 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.34 | mm | 0.0107 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
