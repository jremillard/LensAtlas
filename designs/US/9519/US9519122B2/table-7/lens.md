# Miniature camera lens, 6 elements, 3.88 mm, f/2.8

- lens: US9519122B2/table-7
- source: US9519122B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.88
- f_number: 2.8
- half_field_deg: 35.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system for
pickup". It has 6 elements and 12 aspheric surfaces. The focal length is 3.88 mm at f/2.8, with a
half field of 35.6 degrees.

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
- Half field: 35.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop |
| 2 | 1.377 | 0.442 | 1.514 / 56.8 | element 1, asphere |
| 3 | 11.905 | 0.075 | air | asphere |
| 4 | 5.71 | 0.263 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.698 | 0.413 | air | asphere |
| 6 | -4.303 | 0.25 | 1.634 / 23.8 | element 3, asphere |
| 7 | -13.524 | 0.175 | air | asphere |
| 8 | -7.201 | 0.558 | 1.544 / 55.9 | element 4, asphere |
| 9 | -2.001 | 0.187 | air | asphere |
| 10 | -1.67 | 0.459 | 1.544 / 55.9 | element 5, asphere |
| 11 | -1.058 | 0.325 | air | asphere |
| 12 | 10.526 | 0.426 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.159 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.483 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -4.949 | 2.5575E-01 | -1.7605E-01 | 2.5716E-01 | -2.1051E-01 | 4.7216E-02 | -2.8577E-02 |
| 3 | -1 | -1.2288E-02 | 2.749E-02 | -1.0025E-01 | 1.6833E-01 | -5.6296E-01 | 3.2059E-01 |
| 4 | -50 | -1.7963E-02 | -2.0445E-02 | 2.7939E-01 | -1.1002E+00 | 1.4161E+00 | -6.9901E-01 |
| 5 | -1 | -3.1483E-02 | 4.7505E-02 | 3.3134E-02 | -3.5283E-01 | 4.546E-01 | -1.1413E-01 |
| 6 | -1 | -2.4469E-01 | -1.4571E-01 | 3.6348E-01 | -6.9583E-01 | 3.5097E-01 | 0 |
| 7 | -50 | -1.5906E-01 | -4.4919E-02 | 1.0368E-01 | -6.7559E-02 | 6.7909E-02 | 0 |
| 8 | 14.6 | -6.041E-03 | 3.1349E-02 | -2.0243E-01 | 3.0532E-01 | -1.7715E-01 | 3.6151E-02 |
| 9 | -0.16556 | -1.7114E-02 | 1.1513E-02 | 6.0694E-03 | 2.2606E-04 | 0 | 0 |
| 10 | 0.17807 | 4.0551E-02 | 1.2206E-02 | 3.6176E-03 | 3.1169E-03 | 0 | 0 |
| 11 | -4.2318 | -1.0759E-01 | 1.4816E-01 | -1.3801E-01 | 6.928E-02 | -1.4503E-02 | 8.3865E-04 |
| 12 | -1 | -6.8561E-02 | -2.1641E-02 | 1.2518E-02 | -9.6811E-04 | -1.5681E-04 | 1.7775E-05 |
| 13 | -5.1201 | -7.4185E-02 | 2.1657E-02 | -7.1981E-03 | 1.6416E-03 | -2.1574E-04 | 1.2563E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.88 | mm | 0.0155 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.15 | mm | 0.0652 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.06 | mm | 0.0805 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.91 | mm | 0.0393 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.2 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.43 | mm | 0.0194 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
