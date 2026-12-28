# Miniature camera lens, 5 elements, 4.44 mm, f/2.37

- lens: US9638894B2/embodiment-5
- source: US9638894B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.44
- f_number: 2.37
- half_field_deg: 37.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 4.44 mm at f/2.37, with a half field of 37.2 degrees.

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
- Half field: 37.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.636 | 0.736 | 1.544 / 55.9 | element 1, asphere |
| 2 | 7.43 | 0.057 | air | asphere |
| 3 | infinity | 0.064 | air | stop |
| 4 | 4.535 | 0.25 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.515 | 0.372 | air | asphere |
| 6 | 14.889 | 0.798 | 1.544 / 55.9 | element 3, asphere |
| 7 | -131.347 | 0.388 | air | asphere |
| 8 | 61.904 | 0.795 | 1.65 / 21.4 | element 4, asphere |
| 9 | 37.514 | 0.091 | air | asphere |
| 10 | 2.859 | 0.788 | 1.633 / 23.4 | element 5, asphere |
| 11 | 1.851 | 0.5 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.318 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.013922 | 6.1365E-03 | -2.9344E-02 | 8.6246E-02 | -1.2254E-01 | 8.6418E-02 | -2.4742E-02 | 0 |
| 2 | -90 | -6.0382E-02 | 1.1472E-01 | -1.614E-01 | 1.9222E-01 | -1.6226E-01 | 5.8293E-02 | 0 |
| 4 | -62.7 | -9.2679E-02 | 1.2098E-01 | -2.3306E-02 | -3.5624E-02 | -2.8225E-02 | 4.6216E-02 | 0 |
| 5 | -25.491 | 8.9094E-02 | -1.3154E-01 | 3.8442E-01 | -4.7473E-01 | 2.7227E-01 | -4.0433E-02 | 0 |
| 6 | -1 | -5.2575E-02 | -2.1127E-02 | 1.1428E-01 | -2.5091E-01 | 2.4059E-01 | -9.6054E-02 | 0 |
| 7 | -90 | -4.371E-02 | -1.9523E-02 | -7.6674E-03 | 2.6962E-02 | -3.2873E-02 | 1.7442E-02 | -3.6771E-03 |
| 8 | -68.947 | 2.988E-02 | -9.1345E-02 | 8.0991E-02 | -7.7617E-02 | 4.6136E-02 | -1.8109E-02 | 3.1021E-03 |
| 9 | -18.066 | -7.3865E-02 | 6.1746E-02 | -3.2674E-02 | 8.4208E-03 | -1.0178E-03 | 4.6948E-05 | 0 |
| 10 | -1.762 | -2.4024E-01 | 9.6558E-02 | -1.8147E-02 | 1.4367E-03 | 3.3382E-05 | -1.2798E-05 | 5.8295E-07 |
| 11 | -1.0532 | -1.6791E-01 | 6.5983E-02 | -2.0324E-02 | 4.1506E-03 | -5.1217E-04 | 3.4427E-05 | -9.6793E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.44 | mm | 0.0178 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.69 | mm | 0.0295 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.14 | mm | 0.0731 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 24.62 | mm | 0.197 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -148.46 | mm | 1.19 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.89 | mm | 0.0951 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
