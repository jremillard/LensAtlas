# Miniature camera lens, 5 elements, 5 mm, f/1.85

- lens: US9052491B2/embodiment-6
- source: US9052491B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5
- f_number: 1.85
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly". It
has 5 elements and 10 aspheric surfaces. The focal length is 5 mm at f/1.85, with a half field of
37.1 degrees.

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
- Half field: 37.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.569 | air | stop |
| 2 | 1.824 | 0.88 | 1.544 / 55.9 | element 1, asphere |
| 3 | 15.801 | 0.05 | air | asphere |
| 4 | 9.601 | 0.24 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.121 | 0.461 | air | asphere |
| 6 | 51.094 | 0.59 | 1.544 / 55.9 | element 3, asphere |
| 7 | -15.955 | 0.801 | air | asphere |
| 8 | 27.356 | 0.631 | 1.64 / 23.3 | element 4, asphere |
| 9 | 8.774 | 0.13 | air | asphere |
| 10 | 2.339 | 0.916 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.835 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.433 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.2234 | -2.607E-03 | -9.355E-03 | 2.3699E-02 | -3.0566E-02 | 1.7446E-02 | -4.1308E-03 | 0 |
| 3 | -89.999 | -1.3946E-01 | 2.8721E-01 | -3.0892E-01 | 1.9273E-01 | -6.5902E-02 | 9.1372E-03 | 0 |
| 4 | -73.511 | -2.0683E-01 | 4.5958E-01 | -5.1513E-01 | 3.4658E-01 | -1.2642E-01 | 1.9521E-02 | 0 |
| 5 | -23.381 | 3.8118E-04 | 1.2991E-01 | -1.4404E-01 | 1.0978E-01 | -4.8835E-02 | 1.4492E-02 | 0 |
| 6 | -1.0011 | -6.9388E-02 | 1.6281E-02 | -4.8624E-02 | 6.5608E-02 | -4.5554E-02 | 1.3495E-02 | 0 |
| 7 | -44.562 | -4.7029E-02 | 3.0596E-03 | -3.57E-02 | 6.0347E-02 | -4.5285E-02 | 1.6965E-02 | -2.3989E-03 |
| 8 | -90 | 4.4497E-02 | -7.3932E-02 | 4.5358E-02 | -1.9083E-02 | 3.8855E-03 | -2.8249E-04 | 0 |
| 9 | -16.491 | -4.0421E-02 | 1.8388E-02 | -7.417E-03 | 7.9377E-04 | 6.5298E-05 | -1.0991E-05 | 0 |
| 10 | -2.2774 | -1.9536E-01 | 8.2077E-02 | -2.3539E-02 | 4.5076E-03 | -5.1991E-04 | 3.2402E-05 | -8.3937E-07 |
| 11 | -1.1897 | -1.3139E-01 | 4.7759E-02 | -1.351E-02 | 2.5149E-03 | -2.8022E-04 | 1.6674E-05 | -4.0343E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.71 | mm | 0.0297 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.33 | mm | 0.0586 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.41 | mm | 0.179 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.46 | mm | 0.164 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -43.3 | mm | 0.346 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
