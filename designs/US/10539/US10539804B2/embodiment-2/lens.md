# Miniature camera lens, 5 elements, 3.87 mm, f/2.05

- lens: US10539804B2/embodiment-2
- source: US10539804B2
- example: Embodiment 2, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.87
- f_number: 2.05
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, camera
module and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 3.87
mm at f/2.05, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.339 | air | stop |
| 2 | 1.434 | 0.627 | 1.545 / 56 | element 1, asphere |
| 3 | 7.017 | 0.075 | air | asphere |
| 4 | 11.905 | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 3.23 | 0.176 | air | asphere |
| 6 | infinity | 0.173 | air |  |
| 7 | 25.368 | 0.334 | 1.566 / 37.4 | element 3, asphere |
| 8 | -200 | 0.501 | air | asphere |
| 9 | -7.132 | 0.558 | 1.544 / 56 | element 4, asphere |
| 10 | -1.34 | 0.479 | air | asphere |
| 11 | -3.147 | 0.344 | 1.534 / 55.9 | element 5, asphere |
| 12 | 1.949 | 0.4 | air | asphere |
| 13 | infinity | 0.3 | 1.517 / 64.2 |  |
| 14 | infinity | 0.301 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.087708 | 4.2185E-03 | -1.0722E-02 | 1.0134E-01 | -2.8109E-01 | 3.3367E-01 | -1.59E-01 | 0 |
| 3 | -42.074 | -1.6384E-01 | 2.8299E-01 | -2.0133E-01 | -4.0737E-03 | 7.7646E-03 | 0 | 0 |
| 4 | 7.9293 | -2.6008E-01 | 6.6482E-01 | -6.7146E-01 | 3.0151E-01 | -4.2762E-02 | 0 | 0 |
| 5 | -7.0051 | -9.3578E-02 | 4.6345E-01 | -4.0513E-01 | 1.165E-01 | 1.0293E-01 | 0 | 0 |
| 7 | 48.844 | -2.2593E-01 | -7.7557E-02 | 3.132E-01 | -6.2329E-01 | 3.7296E-01 | 0 | 0 |
| 8 | -99 | -1.9162E-01 | 4.9255E-02 | -2.6034E-01 | 4.9982E-01 | -5.0712E-01 | 2.1081E-01 | 0 |
| 9 | 5.0073 | -4.5721E-02 | -3.8277E-02 | 2.9436E-02 | -4.8924E-02 | 3.4284E-02 | -6.8793E-03 | 0 |
| 10 | -7.5305 | -2.3159E-01 | 3.1239E-01 | -3.282E-01 | 2.2435E-01 | -8.6701E-02 | 1.738E-02 | -1.4194E-03 |
| 11 | -1.0912 | -1.2042E-01 | 8.9331E-02 | -2.9881E-02 | 6.3476E-03 | -8.6531E-04 | 6.8309E-05 | -2.3534E-06 |
| 12 | -14.157 | -8.012E-02 | 3.6782E-02 | -1.2075E-02 | 2.3735E-03 | -2.7878E-04 | 1.8892E-05 | -5.7559E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.87 | mm | 0.0155 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.18 | mm | 0.0254 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.79 | mm | 0.0543 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 39.79 | mm | 0.318 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.93 | mm | 0.0234 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
