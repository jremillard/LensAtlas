# Miniature camera lens, 4 elements, 8.41 mm, f/2.74

- lens: US10306031B2/embodiment-2
- source: US10306031B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.41
- f_number: 2.74
- half_field_deg: 17.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
assembly, imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 8.41 mm at f/2.74, with a half field of 17.1 degrees.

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
- Half field: 17.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.441 | air | stop |
| 2 | 2.424 | 1.265 | 1.545 / 56 | element 1, asphere |
| 3 | 24.69 | 0.365 | air | asphere |
| 4 | 200 | 0.35 | 1.671 / 19.3 | element 2, asphere |
| 5 | 2.061 | 0.221 | air | asphere |
| 6 | 2.02 | 0.983 | 1.65 / 21.5 | element 3, asphere |
| 7 | 8.106 | 0.6 | air | asphere |
| 8 | -2.407 | 0.931 | 1.614 / 26 | element 4, asphere |
| 9 | -3.522 | 3.4 | air | asphere |
| 10 | infinity | 0.21 | 1.517 / 64.2 |  |
| 11 | infinity | 0.326 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.37659 | -9.3697E-04 | 8.4716E-04 | -3.6074E-03 | 1.1683E-03 | -3.1832E-04 | 0 | 0 |
| 3 | 45.53 | 3.927E-02 | -3.3258E-02 | -9.9979E-04 | 3.0156E-03 | -4.9592E-04 | 0 | 0 |
| 4 | -90 | 7.9648E-02 | -6.511E-02 | 3.7244E-02 | -1.1822E-02 | 1.7791E-03 | 0 | 0 |
| 5 | -5.6892 | 7.4676E-03 | -3.7618E-03 | 3.6513E-03 | 1.687E-02 | -5.6791E-03 | 0 | 0 |
| 6 | -0.45302 | -9.7991E-02 | 4.13E-02 | -2.8623E-02 | 1.3362E-02 | 4.644E-03 | -3.7447E-03 | 0 |
| 7 | 20.334 | 1.9059E-02 | 1.3411E-02 | -2.8368E-02 | 3.5898E-02 | -1.4971E-02 | 1.996E-03 | 0 |
| 8 | 0.36062 | 1.6653E-02 | -7.0089E-03 | 3.1175E-02 | -4.9174E-02 | 4.3041E-02 | -1.8099E-02 | 3.2108E-03 |
| 9 | 1.1439 | 3.8496E-03 | -3.3796E-03 | -3.1104E-03 | 6.9763E-03 | -5.4655E-03 | 1.8702E-03 | -2.4113E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.41 | mm | 0.0336 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.84 | mm | 0.0387 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.11 | mm | 0.0249 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.89 | mm | 0.0311 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.16 | mm | 0.145 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
