# Miniature camera lens, 6 elements, 4.183 mm, f/2

- lens: US10656379B2/embodiment-1
- source: US10656379B2
- example: Embodiment 1, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.183
- f_number: 2
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Technologies Pte. Ltd. from the patent "Camera optical lens". It has
6 elements and 12 aspheric surfaces. The focal length is 4.183 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.866 | 0.42 | 1.7458 / 56.3 | element 1, asphere |
| 2 | 2.513 | 0.252 | air | asphere |
| 3 | 3.401 | 0.403 | 1.514 / 56.8 | element 2, asphere |
| 4 | 8.056 | 0.282 | air | asphere |
| 5 | -1584.254 | 0.266 | 1.5807 / 20 | element 3, asphere |
| 6 | -1584.151 | 0.161 | air | asphere |
| 7 | -3.175 | 0.64 | 1.53 / 56.42 | element 4, asphere |
| 8 | -1.478 | 0.049 | air | asphere |
| 9 | -1.455 | 0.259 | 1.707 / 25.6 | element 5, asphere |
| 10 | -4.283 | 0.197 | air | asphere |
| 11 | 1.597 | 1.002 | 1.6886 / 37.91 | element 6, asphere |
| 12 | 1.756 | 0.691 | air | asphere |
| 13 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 14 | infinity | 0.668 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.50693 | -1.1225967E-02 | 8.275544E-03 | -1.1638098E-02 | 1.3597078E-02 | -9.959411E-03 | 3.211763E-03 | -2.28566E-04 |
| 2 | 1.1965 | -1.7917688E-02 | -6.93927E-04 | 2.010762E-03 | 8.97599E-05 | -9.677745E-03 | 7.01961E-03 | -2.500364E-03 |
| 3 | -17.36 | 3.542657E-03 | -4.8329598E-02 | -2.882794E-03 | 3.3672524E-02 | -6.6939491E-02 | 3.1855171E-02 | -2.905604E-03 |
| 4 | 8.1405 | -6.266171E-02 | -3.2962073E-02 | -3.5914999E-02 | 5.6165886E-02 | -6.5600252E-02 | 3.3496522E-02 | -4.012621E-03 |
| 5 | -3882700000000000000000000000000000000000 | -7.3173783E-02 | -4.8310214E-02 | -4.8471481E-02 | -7.110659E-03 | 2.4158409E-02 | 2.714519E-03 | -2.530861E-03 |
| 6 | -73967000 | -3.2490115E-02 | 5.0352434E-02 | -1.4868942E-01 | 1.6068409E-01 | -9.5065845E-02 | 2.2768551E-02 | 5.57078E-04 |
| 7 | 4.3773 | -3.4664225E-02 | 4.4423806E-02 | 6.3383247E-02 | -5.4839959E-02 | -1.0786422E-02 | 2.2454412E-02 | -4.861871E-03 |
| 8 | -0.3598 | 8.732878E-03 | -4.0930683E-02 | 5.9748774E-02 | -3.640046E-02 | 1.6734178E-02 | -2.851292E-03 | 1.19633E-04 |
| 9 | -7.1048 | 3.29086E-04 | -1.8704355E-01 | 3.7058621E-01 | -4.3324906E-01 | 2.9995841E-01 | -1.1032396E-01 | 1.631166E-02 |
| 10 | 0.15105 | -1.5593672E-01 | 2.4229187E-01 | -2.5813956E-01 | 1.7175779E-01 | -6.4025755E-02 | 1.23E-02 | -9.6E-04 |
| 11 | -10.947 | -1.5593672E-01 | 2.8249781E-02 | -1.905793E-03 | -2.37234E-04 | 0 | 0 | 0 |
| 12 | -5.3218 | -1.0511044E-01 | 1.6127567E-02 | -2.901687E-03 | 3.13051E-04 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.183 | mm | 0.0167 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The F-number is the one the patent names for the invention as a whole, not next to the table.
