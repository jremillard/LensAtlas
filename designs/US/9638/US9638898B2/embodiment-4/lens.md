# Miniature camera lens, 5 elements, 3.927 mm, f/2.41

- lens: US9638898B2/embodiment-4
- source: US9638898B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.927
- f_number: 2.41
- half_field_deg: 35.99
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 3.927 mm at f/2.41, with a half field of 35.99
degrees.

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
- Half field: 35.992 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop in the patent, stop |
| 2 | 1.9896 | 0.5794 | 1.535 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -11.5862 | 0.023 | air | 2 in the patent, asphere |
| 4 | 3.4089 | 0.28 | 1.635 / 23.911 | 3 in the patent, element 2, asphere |
| 5 | 1.5053 | 0.338 | air | 4 in the patent, asphere |
| 6 | 5.2349 | 0.444 | 1.535 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -82.435 | 0.5669 | air | 6 in the patent, asphere |
| 8 | 4.1708 | 0.5071 | 1.535 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 2.338 | 0.2655 | air | 8 in the patent, asphere |
| 10 | 1.0415 | 0.5817 | 1.535 / 56.16 | 9 in the patent, element 5, asphere |
| 11 | 1.0059 | 0.31 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.517 / 64.198 | 11 in the patent |
| 13 | infinity | 0.6061 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.419E-02 | 1.044E-03 | -2.606E-02 | -7.802E-03 | 0 | 0 | 0 |
| 3 | 0 | 2.136E-02 | -9.114E-02 | 5.387E-02 | -1.741E-02 | 0 | 0 | 0 |
| 4 | 0 | -6.859E-02 | 1.963E-02 | 1.06E-03 | 1.743E-02 | 0 | 0 | 0 |
| 5 | 0 | -1.355E-01 | 9.104E-02 | -6.635E-02 | 3.038E-02 | 0 | 0 | 0 |
| 6 | 0 | -4.235E-02 | 1.591E-02 | -6.362E-03 | 3.044E-03 | 2.84E-03 | 3.269E-03 | -1.002E-03 |
| 7 | 0 | -5.046E-02 | -3.24E-02 | 3.952E-02 | -3.934E-03 | -9.838E-03 | 6.026E-03 | 1.288E-03 |
| 8 | 0 | 1.653E-02 | -7.552E-02 | 3.918E-02 | -2.084E-02 | 4.57E-03 | 0 | 0 |
| 9 | -54.2 | 3.501E-02 | -2.988E-02 | 4.663E-03 | -1.007E-03 | 0 | 0 | 0 |
| 10 | -5.811 | -1.15E-01 | -2.995E-03 | 1.418E-02 | -9.493E-04 | -8.722E-04 | -1.338E-04 | 5.943E-05 |
| 11 | -4.075 | -9.008E-02 | 1.957E-02 | -3.245E-03 | 3.758E-04 | -1.061E-05 | -8.592E-06 | 1.045E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.927 | mm | 0.0157 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.211 | mm | 0.0257 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.457 | mm | 0.0357 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.185 | mm | 0.0735 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -10.97 | mm | 0.0878 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 11.643 | mm | 0.0931 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.992 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated -4.5023): patent's single-lens focal lengths are about
  0.4% (crown) to 0.9% (flint) shorter than d-line values, as for a reference near 555 nm; the flint
  f2 therefore misses.
