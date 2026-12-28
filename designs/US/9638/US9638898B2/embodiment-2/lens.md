# Miniature camera lens, 5 elements, 4.132 mm, f/2.05

- lens: US9638898B2/embodiment-2
- source: US9638898B2
- example: Embodiment 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.132
- f_number: 2.05
- half_field_deg: 34.66
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 4.132 mm at f/2.05, with a half field of 34.66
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
- Half field: 34.665 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop in the patent, stop |
| 2 | 2.317 | 0.703 | 1.535 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -6.466 | 0.023 | air | 2 in the patent, asphere |
| 4 | 4.3996 | 0.3216 | 1.614 / 25.577 | 3 in the patent, element 2, asphere |
| 5 | 1.6494 | 0.3864 | air | 4 in the patent, asphere |
| 6 | 5.032 | 0.4858 | 1.535 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | 20.301 | 0.5099 | air | 6 in the patent, asphere |
| 8 | 3.75 | 0.6418 | 1.535 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 2.2043 | 0.239 | air | 8 in the patent, asphere |
| 10 | 1.0761 | 0.6148 | 1.535 / 56.16 | 9 in the patent, element 5, asphere |
| 11 | 1.1228 | 0.31 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.517 / 64.198 | 11 in the patent |
| 13 | infinity | 0.6672 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.099E-02 | -4.167E-03 | -6.781E-03 | -6.771E-03 | 0 | 0 | 0 |
| 3 | 0 | 2.086E-02 | -7.287E-02 | 3.669E-02 | -1.165E-02 | 0 | 0 | 0 |
| 4 | 0 | -5.4E-02 | 8.212E-03 | -1.508E-02 | 1.249E-02 | 0 | 0 | 0 |
| 5 | 0 | -1.133E-01 | 7.166E-02 | -6.39E-02 | 2.004E-02 | 0 | 0 | 0 |
| 6 | 0 | -2.958E-02 | 2.067E-02 | -6.801E-03 | -3.312E-03 | 1.848E-03 | 3.163E-03 | -1.033E-03 |
| 7 | 0 | -4.349E-02 | -2.855E-02 | 2.643E-02 | 3.512E-04 | -6.477E-03 | 1.632E-03 | 1.211E-03 |
| 8 | 0 | 1.49E-02 | -6.94E-02 | 3.936E-02 | -2.208E-02 | 4.611E-03 | 0 | 0 |
| 9 | -45.11 | 3.359E-02 | -1.927E-02 | 4.407E-04 | -3.767E-04 | 0 | 0 | 0 |
| 10 | -5.884 | -9.054E-02 | -6.254E-03 | 1.213E-02 | -6.063E-04 | -7.167E-04 | -1.384E-04 | 5.204E-05 |
| 11 | -4.018 | -8.187E-02 | 1.706E-02 | -2.759E-03 | 3.289E-04 | -1.526E-05 | -5.627E-06 | 7.311E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.132 | mm | 0.0165 | printed | TABLE-US-00002 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.269 | mm | 0.0262 | printed | TABLE-US-00002 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.456 | mm | 0.0356 | printed | TABLE-US-00002 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 12.325 | mm | 0.0986 | printed | TABLE-US-00002 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -11.651 | mm | 0.0932 | printed | TABLE-US-00002 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 8.607 | mm | 0.0689 | printed | TABLE-US-00002 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.665 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated -4.49748): patent's single-lens focal lengths are
  about 0.4% (crown) to 0.9% (flint) shorter than d-line values, as for a reference near 555 nm; the
  flint f2 therefore misses.
