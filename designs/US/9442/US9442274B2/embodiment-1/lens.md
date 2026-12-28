# Miniature camera lens, 6 elements, 4.01 mm, f/1.9

- lens: US9442274B2/embodiment-1
- source: US9442274B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.01
- f_number: 1.9
- half_field_deg: 37.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and mobile terminal". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.01 mm at f/1.9, with a half field of 37.1 degrees.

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
| 1 | infinity | -0.244 | air | stop |
| 2 | 2.025 | 0.616 | 1.544 / 55.9 | element 1, asphere |
| 3 | 157.158 | 0.118 | air | asphere |
| 4 | 3.176 | 0.292 | 1.65 / 21.4 | element 2, asphere |
| 5 | 1.859 | 0.576 | air | asphere |
| 6 | 43.655 | 0.278 | 1.535 / 55.7 | element 3, asphere |
| 7 | -3.873 | 0.196 | air | asphere |
| 8 | -1.153 | 0.482 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.377 | 0.05 | air | asphere |
| 10 | -5.709 | 0.349 | 1.64 / 23.3 | element 5, asphere |
| 11 | -20.948 | 0.05 | air | asphere |
| 12 | 1.401 | 0.8 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.38 | 0.5 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.839 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.94815 | -2.2951E-02 | 2.2564E-02 | -8.0335E-02 | 7.9651E-02 | -3.8137E-02 | -9.56E-04 | 0 |
| 3 | -1 | -6.0032E-02 | 3.2957E-02 | 4.8636E-02 | -1.5823E-01 | 1.1429E-01 | -3.0549E-02 | 0 |
| 4 | -1 | -1.5085E-01 | 1.0162E-01 | 5.1027E-02 | -2.2253E-01 | 1.6797E-01 | -3.7803E-02 | 0 |
| 5 | -4.1393 | -4.6188E-02 | 4.4825E-02 | 6.7158E-02 | -1.9538E-01 | 1.5336E-01 | -4.4335E-02 | 0 |
| 6 | -1 | -7.0437E-02 | -1.293E-01 | 3.3448E-01 | -6.2648E-01 | 4.7669E-01 | -1.2847E-01 | 1.9329E-03 |
| 7 | 1 | 3.5278E-02 | -1.1281E-01 | 2.0997E-01 | -3.183E-01 | 2.1785E-01 | -5.8816E-02 | 5.615E-03 |
| 8 | -5.1888 | -4.8174E-02 | 1.1664E-01 | -4.0743E-02 | 5.4138E-03 | -1.3382E-03 | 3.4642E-04 | 0 |
| 9 | -1.3152 | -2.5599E-02 | 1.142E-01 | -1.5067E-01 | 1.3205E-01 | -5.7848E-02 | 1.1908E-02 | -9.2453E-04 |
| 10 | -9.7469 | 2.5593E-02 | -2.333E-02 | 7.8411E-03 | -1.3612E-03 | 1.4495E-04 | -6.5429E-05 | 0 |
| 11 | 1.8346 | -8.2265E-03 | -1.3635E-02 | 9.4654E-03 | -2.8654E-03 | 5.6722E-04 | -9.0844E-05 | 7.1724E-06 |
| 12 | -5.6673 | -5.5558E-02 | -1.5016E-02 | 1.189E-02 | -2.5316E-03 | 2.408E-04 | -9.0214E-06 | 3.0208E-08 |
| 13 | -3.7975 | -5.6705E-02 | 8.2426E-03 | -6.3618E-04 | -9.8906E-05 | 2.8684E-05 | -3.0826E-06 | 1.5358E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.01 | mm | 0.016 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.76 | mm | 0.0301 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.56 | mm | 0.0605 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 6.66 | mm | 0.0533 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -54.29 | mm | 0.434 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.38 | mm | 0.099 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 13.59 | mm | 0.109 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The blank cells of the A16 rows are lost in the patent text; which surfaces carry the values (6,
  7, 9, 11, 12, 13) was found from the sharpness of the image.
