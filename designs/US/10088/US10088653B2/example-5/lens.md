# Miniature camera lens, 5 elements, 3.06 mm, f/2.4

- lens: US10088653B2/example-5
- source: US10088653B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.06
- f_number: 2.4
- half_field_deg: 43.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ZHEJIANG SUNNY OPTICS CO., LTD. from the patent "Camera lens assembly".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.06 mm at f/2.4, with a half field
of 43.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.1518 behind surface 1, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.025 | 0.4542 | 1.5 / 81.6 | element 1, asphere |
| 2 | 2.6841 | 0.2029 | air | asphere |
| 3 | -116.1146 | 0.2181 | 1.54 / 56.1 | element 2, asphere |
| 4 | 197.3175 | 0.2676 | air | asphere |
| 5 | -113.2418 | 0.2304 | 1.64 / 23.5 | element 3, asphere |
| 6 | 4.7083 | 0.299 | air | asphere |
| 7 | 3.0829 | 0.6616 | 1.54 / 56.1 | element 4, asphere |
| 8 | -1.1511 | 0.2625 | air | asphere |
| 9 | -0.7493 | 0.24 | 1.54 / 56.1 | element 5, asphere |
| 10 | 69.547 | 0.2053 | air | asphere |
| 11 | infinity | 0.21 | 1.52 / 64.2 |  |
| 12 | infinity | 0.3514 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.2668 | 9.7462E-02 | 1.0082E+00 | -7.7237E+00 | 3.879E+01 | -1.1034E+02 | 1.6383E+02 | -9.6982E+01 |
| 2 | -24.6084 | 1.8084E-01 | -3.3116E-01 | -7.8112E-01 | 7.2805E+00 | -2.6902E+01 | 4.0614E+01 | -1.7204E+01 |
| 3 | -99.12 | -2.9087E-01 | 1.3198E+00 | -1.4321E+01 | 7.5033E+01 | -2.2519E+02 | 3.3499E+02 | -1.6766E+02 |
| 4 | -85.36 | -2.0392E-01 | -6.6358E-01 | 8.588E+00 | -5.3153E+01 | 1.7444E+02 | -2.9414E+02 | 2.0957E+02 |
| 5 | -100 | -6.8442E-01 | 5.4893E-01 | 5.7538E-01 | -1.1135E+01 | 3.6267E+01 | -5.3232E+01 | 2.8651E+01 |
| 6 | -1.6781 | -6.7776E-01 | 9.9467E-01 | -1.8899E+00 | 2.4717E+00 | -1.5766E+00 | 4.3798E-01 | -4.7918E-02 |
| 7 | -3.1864 | -2.1781E-01 | 2.1654E-01 | -2.7748E-01 | 1.4636E-01 | -1.8613E-02 | -6.2067E-03 | 1.3508E-03 |
| 8 | -7.5114 | -3.9383E-01 | 7.2158E-01 | -6.5083E-01 | 3.2096E-01 | -8.851E-02 | 1.2707E-02 | -7.3672E-04 |
| 9 | -1.1704 | 2.2116E-01 | -5.289E-02 | 6.0788E-03 | -3.452E-04 | 8.6718E-06 | 2.803E-08 | 2.0577E-08 |
| 10 | 156.8206 | 1.8798E-02 | -2.6606E-02 | 6.3884E-03 | -6.3538E-04 | 2.5139E-05 | -9.8651E-07 | -5.5395E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0122 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 3.05 | mm | 0.0244 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -133.86 | mm | 1.07 | printed | lens table of Example 5 in text.md |
| f_element3 | focal length of element 3 in air |  | -7 | mm | 0.056 | printed | lens table of Example 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 1.62 | mm | 0.013 | printed | lens table of Example 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -1.36 | mm | 0.0109 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- **Doubtful values:** a ray tracer gives other values than these: `f_element2` (calculated
  -135.335), `f_element3` (calculated -7.05768), `f_element4` (calculated 1.6421), `f_element5`
  (calculated -1.37116). The patent means something else, or the number was misread.
- The paraxial focus is up to 0.07 mm in front of the printed image plane. The indices are printed
  with two decimals only, which explains it.
