# Wide-angle lens, 5 elements, 1.46 mm, f/2.12

- lens: US10656382B2/embodiment-2
- source: US10656382B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.46
- f_number: 2.12
- half_field_deg: 53.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 1.46 mm at f/2.12, with a half field of 53.8 degrees.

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
- Half field: 53.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -9.759 | 0.896 | 1.544 / 56 | element 1, asphere |
| 2 | 1.847 | 0.419 | air | asphere |
| 3 | infinity | 0.035 | air | stop |
| 4 | 2.625 | 0.738 | 1.544 / 56 | element 2, asphere |
| 5 | -0.982 | 0.03 | air | asphere |
| 6 | 3.176 | 0.25 | 1.66 / 20.4 | element 3, asphere |
| 7 | 1.459 | 0.167 | air | asphere |
| 8 | -5.714 | 0.8 | 1.544 / 56 | element 4, asphere |
| 9 | -0.881 | 0.035 | air | asphere |
| 10 | 1.03 | 0.32 | 1.66 / 20.4 | element 5, asphere |
| 11 | 0.596 | 0.4 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.409 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -29.334 | 1.4099E-01 | -7.2155E-02 | 3.1438E-02 | -7.4187E-03 | 5.6619E-04 | 0 | 0 |
| 2 | -20.93 | 9.2215E-01 | -6.4899E-01 | 1.22E+00 | 1.6144E+00 | 0 | 0 | 0 |
| 4 | -3.348 | 3.2594E-02 | -1.2951E-01 | 3.3507E-02 | -2.0409E+00 | 0 | 0 | 0 |
| 5 | -1.5934 | -1.8603E-01 | 4.4494E-01 | -1.9114E+00 | 3.3163E+00 | -3.7057E+00 | 0 | 0 |
| 6 | -85.556 | -2.5976E-01 | 1.3052E-01 | -9.4941E-02 | -1.6961E-02 | -2.3713E-01 | 0 | 0 |
| 7 | -6.8696 | -2.5246E-01 | 3.6467E-01 | -3.2032E-01 | 2.0884E-01 | -4.2467E-02 | 0 | 0 |
| 8 | -89.574 | 2.5335E-01 | -5.7296E-01 | 1.0938E+00 | -1.1109E+00 | 6.1183E-01 | -1.4104E-01 | 0 |
| 9 | -1.0581 | -3.0011E-01 | 2.0066E+00 | -5.4267E+00 | 8.3773E+00 | -7.3425E+00 | 3.4194E+00 | -6.4937E-01 |
| 10 | -9.524 | -5.6466E-01 | 4.7747E-01 | -6.3737E-01 | 6.5367E-01 | -5.3248E-01 | 2.3629E-01 | -3.7447E-02 |
| 11 | -3.5854 | -5.0933E-01 | 5.9459E-01 | -5.1218E-01 | 2.8429E-01 | -9.7106E-02 | 1.8027E-02 | -1.3708E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.46 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.78 | mm | 0.0222 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.42 | mm | 0.0114 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -4.34 | mm | 0.0347 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.81 | mm | 0.0145 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -3.03 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
