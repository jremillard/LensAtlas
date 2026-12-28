# Miniature camera lens, 6 elements, 3.55 mm, f/2.32

- lens: US9557530B2/embodiment-5
- source: US9557530B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.55
- f_number: 2.32
- half_field_deg: 38.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.55 mm at f/2.32, with a half field of 38.3 degrees.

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
- Half field: 38.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.139 | air | stop |
| 2 | 1.843 | 0.343 | 1.514 / 56.8 | element 1, asphere |
| 3 | 1.744 | 0.091 | air | asphere |
| 4 | 1.327 | 0.26 | 1.544 / 55.9 | element 2, asphere |
| 5 | 2.152 | 0.086 | air | asphere |
| 6 | 1.294 | 0.204 | 1.544 / 55.9 | element 3, asphere |
| 7 | 1.199 | 0.192 | air | asphere |
| 8 | -28.639 | 0.711 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.947 | 0.05 | air | asphere |
| 10 | -3.506 | 0.486 | 1.633 / 23.4 | element 5, asphere |
| 11 | 8.66 | 0.28 | air | asphere |
| 12 | 1.258 | 0.819 | 1.535 / 55.7 | element 6, asphere |
| 13 | 1.304 | 0.3 | air | asphere |
| 14 | infinity | 0.175 | 1.517 / 64.2 |  |
| 15 | infinity | 0.757 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.3849 | -4.6543E-02 | 6.2987E-02 | -2.4029E-01 | 5.4912E-01 | -7.4216E-01 | 3.2049E-01 | 0 |
| 3 | -7.9572 | -1.1944E-01 | -1.5403E-01 | -5.701E-02 | 4.3849E-01 | -6.346E-01 | 2.4876E-01 | 0 |
| 4 | -2.7565 | 7.0433E-03 | -8.7082E-02 | -2.9388E-01 | -4.6186E-02 | 2.6966E-01 | -1.9897E-01 | 0 |
| 5 | 3.5833 | -1.5574E-01 | 4.34E-01 | -1.0701E+00 | 4.1111E-01 | 8.7231E-01 | -7.9116E-01 | 0 |
| 6 | -0.039988 | -5.5274E-01 | 2.4644E-01 | -6.5975E-01 | 1.4427E+00 | -8.9361E-01 | 5.4804E-02 | 0 |
| 7 | -5.6351 | 1.2611E-01 | -7.5362E-01 | 1.389E+00 | -1.4029E+00 | 8.2849E-01 | -2.6101E-01 | 0 |
| 8 | -10.834 | 8.5749E-02 | -5.9867E-02 | 3.2292E-01 | -7.0747E-01 | 8.0248E-01 | -4.5328E-01 | 7.7647E-02 |
| 9 | -1.0067 | -5.8589E-01 | 1.5796E+00 | -3.0255E+00 | 3.7494E+00 | -2.6604E+00 | 9.6093E-01 | -1.2206E-01 |
| 10 | -39.328 | -8.4811E-01 | 2.1574E+00 | -3.9771E+00 | 4.8839E+00 | -3.5243E+00 | 1.3176E+00 | -1.9756E-01 |
| 11 | -2.4664 | -6.496E-01 | 1.2294E+00 | -1.5933E+00 | 1.3715E+00 | -6.9224E-01 | 1.8389E-01 | -1.9912E-02 |
| 12 | -0.68646 | -6.6802E-01 | 5.9956E-01 | -4.9153E-01 | 2.8246E-01 | -9.6393E-02 | 1.7545E-02 | -1.3262E-03 |
| 13 | -1.1558 | -2.7852E-01 | 1.5701E-01 | -7.113E-02 | 2.2019E-02 | -4.3236E-03 | 4.8254E-04 | -2.3172E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.55 | mm | 0.0142 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 357.82 | mm | 2.86 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.72 | mm | 0.0458 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -123.83 | mm | 0.991 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.8 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.88 | mm | 0.031 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.24 | mm | 0.0739 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
