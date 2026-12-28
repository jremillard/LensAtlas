# Miniature camera lens, 5 elements, 5.05 mm, f/2.58

- lens: US8345358B2/embodiment-1
- source: US8345358B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.05
- f_number: 2.58
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largen Precision Co., Ltd. from the patent "Image-capturing optical lens
assembly". It has 5 elements and 8 aspheric surfaces. The focal length is 5.05 mm at f/2.58, with a
half field of 36.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.9582 | 0.5 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.55056 | 2.19 | air | asphere |
| 3 | 4.8631 | 1.417 | 1.544 / 55.9 | element 2, asphere |
| 4 | 90.9091 | 0.15 | air | asphere |
| 5 | infinity | -0.05 | air | stop |
| 6 | 5.636 | 2.999 | 1.62 / 60.3 | element 3 |
| 7 | -5.636 | 0.187 | air |  |
| 8 | 11.2167 | 0.318 | 1.634 / 23.8 | element 4, asphere |
| 9 | 2.73118 | 0.21 | air | asphere |
| 10 | 9.1145 | 0.711 | 1.544 / 55.9 | element 5, asphere |
| 11 | -6.8188 | 3 | air | asphere |
| 12 | infinity | 0.3 | 1.516 / 64.1 |  |
| 13 | infinity | 2.859 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -2.66212 | -9.91825E-04 | -1.06236E-03 | 1.50007E-04 | -7.33746E-06 | 0 | 0 |
| 2 | -0.985189 | 1.93492E-02 | -1.0588E-03 | 1.93798E-04 | -3.18585E-05 | 0 | 0 |
| 3 | 0 | 8.02061E-03 | 1.70387E-03 | -4.65386E-04 | 1.01368E-04 | 0 | 0 |
| 4 | 181.788 | 4.70355E-03 | 2.56067E-03 | -8.41304E-04 | 2.53861E-04 | 0 | 0 |
| 8 | -99 | -3.57307E-02 | 9.47609E-03 | -9.33684E-04 | -5.84118E-05 | 1.10023E-05 | -4.17134E-07 |
| 9 | -7.57922 | -2.34316E-03 | 1.71494E-03 | 3.60013E-04 | -1.10415E-04 | 0 | 0 |
| 10 | -1 | 1.31669E-02 | 3.62072E-04 | -2.27327E-04 | 1.3956E-05 | 0 | 0 |
| 11 | -65.7179 | -1.04651E-02 | 9.49392E-03 | -1.86708E-03 | 1.55424E-04 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.05 | mm | 0.0202 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -4.37 | mm | 0.035 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 9.39 | mm | 0.0751 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.06 | mm | 0.0405 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.78 | mm | 0.0462 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 7.28 | mm | 0.0582 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
