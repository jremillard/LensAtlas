# Miniature camera lens, 5 elements, 5.58 mm, f/3.1

- lens: US9581789B2/embodiment-13
- source: US9581789B2
- example: Embodiment 13, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.58
- f_number: 3.1
- half_field_deg: 18.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.58 mm at f/3.1, with a half field of 18.5 degrees.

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
- Half field: 18.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.36 | air | stop |
| 2 | 1.268 | 0.678 | 1.53 / 55.8 | element 1, asphere |
| 3 | -15.237 | 0.158 | air | asphere |
| 4 | -9.173 | 0.313 | 1.64 / 23.3 | element 2, asphere |
| 5 | 3.069 | 0.298 | air | asphere |
| 6 | -5.905 | 0.436 | 1.639 / 23.5 | element 3, asphere |
| 7 | -3.67 | 0.045 | air | asphere |
| 8 | -2.933 | 0.539 | 1.53 / 55.8 | element 4, asphere |
| 9 | -11.058 | 0.828 | air | asphere |
| 10 | -3.902 | 1.2 | 1.53 / 55.8 | element 5, asphere |
| 11 | -11.816 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.501 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -5.165 | 2.9161E-01 | -2.2545E-01 | 2.5696E-01 | -1.9087E-01 | 9.4414E-02 | -2.6504E-02 |
| 3 | -47.861 | -9.4126E-02 | 1.3505E-01 | -3.0325E-02 | -8.0395E-02 | 5.1581E-02 | -6.0818E-03 |
| 4 | 63.562 | -6.1392E-02 | 1.7399E-01 | 6.0834E-01 | -2.5832E+00 | 3.4932E+00 | -1.6609E+00 |
| 5 | 6.4419 | 1.6018E-01 | 5.975E-02 | 1.3251E+00 | -4.9902E+00 | 9.4169E+00 | -6.0085E+00 |
| 6 | 12.368 | -3.2905E-02 | 2.2809E-01 | -3.4222E-01 | 8.3654E-01 | -5.8703E-01 | 0 |
| 7 | 13.261 | -3.3753E-01 | 1.4567E+00 | -3.6661E+00 | 4.8207E+00 | -2.4979E+00 | 0 |
| 8 | 5.8492 | -1.26E-01 | 1.1044E+00 | -2.7296E+00 | 1.7429E+00 | 1.6553E+00 | -1.898E+00 |
| 9 | 87.742 | 1.7575E-01 | 1.8763E-01 | -9.5792E-01 | 1.1904E+00 | -6.684E-01 | 1.4473E-01 |
| 10 | -58.678 | -9.7311E-02 | 1.0669E-01 | -6.8564E-02 | -1.3576E-04 | -3.2452E-04 | 2.8711E-03 |
| 11 | 27.878 | -1.5125E-02 | -1.1608E-02 | 1.7306E-02 | -9.1025E-03 | 1.9191E-03 | -1.1383E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.58 | mm | 0.0223 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.24 | mm | 0.0179 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.56 | mm | 0.0285 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 14.1 | mm | 0.113 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.71 | mm | 0.0617 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.6 | mm | 0.0928 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
