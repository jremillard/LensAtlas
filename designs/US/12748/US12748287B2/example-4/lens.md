# Wide-angle lens, 7 elements, 8.41 mm, f/2.88

- lens: US12748287B2/example-4
- source: US12748287B2
- example: Example 4, in text.md
- type: wide-angle lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.41
- f_number: 2.88
- half_field_deg: 50.47
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup
apparatus". It has 7 elements and 14 aspheric surfaces. The focal length is 8.41 mm at f/2.88, with
a half field of 50.47 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 50.47 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 51.523 | 0.9 | 1.53504 / 55.7 | element 1, asphere |
| 2 | 27.071 | 2.16 | air | asphere |
| 3 | -9.038 | 0.9 | 1.53504 / 55.7 | element 2, asphere |
| 4 | 20.238 | 1.89 | air | asphere |
| 5 | 4.85 | 1.74 | 1.5665 / 37.6 | element 3, asphere |
| 6 | 11.149 | 2.82 | air | asphere |
| 7 | infinity | 1.09 | air |  |
| 8 | infinity | 1.34 | air |  |
| 9 | 11.402 | 2.87 | 1.53504 / 55.7 | element 4, asphere |
| 10 | -14.044 | 1.28 | air | asphere |
| 11 | -3.237 | 0.9 | 1.6707 / 19.3 | element 5, asphere |
| 12 | -6.923 | 0.25 | air | asphere |
| 13 | 38.368 | 2.84 | 1.53504 / 55.7 | element 6, asphere |
| 14 | -6.796 | 0.3 | air | asphere |
| 15 | 3.419 | 1.5 | 1.53504 / 55.7 | element 7, asphere |
| 16 | 3.263 | 5.5 | air | asphere |
| 17 | infinity | 1 | 1.51633 / 64.1 |  |
| 18 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 6.55233E-06 | -1.20848E-08 | -1.08467E-10 | 0 |
| 2 | 0 | -1.16368E-05 | -1.86912E-08 | -1.12917E-09 | 0 |
| 3 | -14.1073 | 0.00119583 | -1.95674E-05 | 1.68752E-07 | -8.13412E-10 |
| 4 | 7.60927 | 2.63081E-04 | 6.13058E-05 | -1.94984E-06 | 1.16964E-08 |
| 5 | 0.0290553 | -0.00260931 | 1.35053E-04 | -3.52506E-06 | 0 |
| 6 | 6.35254 | -4.50061E-05 | 2.29636E-05 | 1.17117E-06 | -9.77895E-08 |
| 9 | -12.9476 | 6.70861E-04 | -7.38222E-05 | 2.38318E-06 | -1.42404E-07 |
| 10 | -38.1471 | -0.00202368 | 2.70207E-05 | 2.02868E-06 | -1.87053E-07 |
| 11 | -3.71165 | -0.00437425 | 5.29985E-04 | -2.10773E-05 | 2.8204E-07 |
| 12 | -1.75018 | 8.54845E-04 | 4.01604E-05 | -6.75414E-07 | -1.44633E-08 |
| 13 | 0 | 3.67917E-04 | -2.03864E-05 | -1.19285E-06 | 2.44324E-08 |
| 14 | 0 | 9.64279E-04 | 6.10981E-05 | -3.70667E-06 | 5.73442E-08 |
| 15 | -2.12376 | -2.09197E-04 | -4.43678E-05 | 1.04209E-06 | -7.1035E-09 |
| 16 | -1.60337 | -0.00175759 | 1.67829E-05 | 4.06969E-08 | -1.19228E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.41 | mm | 0.0336 | printed | lens table of Example 4 in text.md |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 7.16 | mm | 0.0286 | printed | lens table of Example 4 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The aspheric table was missing here and was added from the text of the patent. A8 of surface 3 is
  printed as 1.68752 without its power of ten. E-07 is used, as in the other examples.
