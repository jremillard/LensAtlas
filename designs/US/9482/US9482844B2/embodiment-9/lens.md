# Miniature camera lens, 5 elements, 3.1 mm, f/2.4

- lens: US9482844B2/embodiment-9
- source: US9482844B2
- example: Embodiment 9, TABLE-US-00024 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.1
- f_number: 2.4
- half_field_deg: 36.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.1 mm at f/2.4, with a half field of 36.3 degrees.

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
- Half field: 36.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.264 | 0.447 | 1.542 / 62.9 | element 1, asphere |
| 2 | -46.969 | -0.002 | air | asphere |
| 3 | infinity | 0.081 | air | stop |
| 4 | 6.215 | 0.24 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.877 | 0.28 | air | asphere |
| 6 | 4.603 | 0.26 | 1.65 / 21.5 | element 3, asphere |
| 7 | 4.175 | 0.17 | air | asphere |
| 8 | -3.448 | 0.518 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.008 | 0.307 | air | asphere |
| 10 | -122.932 | 0.328 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.168 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.261 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -3.8075 | 1.7611E-01 | -2.0161E-01 | 6.7898E-03 | -3.3441E-01 | 3.9061E-01 | -2.8069E-01 | 0 |
| 2 | -94.348 | -3.1147E-01 | 9.0059E-01 | -1.8436E+00 | 1.6676E+00 | -2.0304E-01 | -7.18E-01 | 0 |
| 4 | -99 | -2.8079E-01 | 1.6954E+00 | -2.6553E+00 | 2.4578E+00 | -2.1237E+00 | 2.79E+00 | 0 |
| 5 | -13.576 | 1.8589E-02 | 1.1949E+00 | -2.9934E+00 | 8.8668E+00 | -1.7892E+01 | 1.6463E+01 | 0 |
| 6 | -99 | -3.7944E-01 | 1.0348E-01 | 1.229E-01 | 8.4576E-02 | 1.2476E+00 | -2.4544E+00 | 0 |
| 7 | -73.564 | -2.6295E-01 | 2.0798E-02 | 2.4777E-01 | -2.7695E-03 | 1.2937E-01 | -3.2236E-01 | 0 |
| 8 | -2.9247 | -3.8621E-02 | 1.9426E-01 | -9.2634E-01 | 3.2468E+00 | -4.9098E+00 | 3.4521E+00 | -9.6229E-01 |
| 9 | -4.2687 | -2.7734E-01 | 6.1601E-01 | -1.2493E+00 | 2.0264E+00 | -1.682E+00 | 6.6274E-01 | -1.0081E-01 |
| 10 | -99 | -5.3295E-01 | 5.5581E-01 | -6.2157E-01 | 4.9592E-01 | -2.095E-01 | 4.463E-02 | -4.0987E-03 |
| 11 | -8.0733 | -2.7405E-01 | 2.0488E-01 | -1.3603E-01 | 5.4579E-02 | -1.1766E-02 | 9.9947E-04 | -7.4416E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.1 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.28 | mm | 0.0182 | printed | TABLE-US-00024 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.3 | mm | 0.051 | printed | TABLE-US-00024 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -90.88 | mm | 0.727 | printed | TABLE-US-00024 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.44 | mm | 0.0195 | printed | TABLE-US-00024 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.16 | mm | 0.0173 | printed | TABLE-US-00024 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.93 | mm | 0.006 | printed | TABLE-US-00024 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.908). The patent means something else, or the number was misread.
