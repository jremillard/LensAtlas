# Miniature camera lens, 6 elements, 8.02 mm, f/2.8

- lens: US10698178B2/embodiment-10
- source: US10698178B2
- example: Embodiment 10, TABLE-US-00027 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.02
- f_number: 2.8
- half_field_deg: 12.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 8.02 mm at f/2.8, with a half field of 12.6 degrees.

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
- Half field: 12.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.752 | 0.514 | 1.545 / 56.1 | element 1, asphere |
| 2 | 9.849 | 0.123 | air | asphere |
| 3 | -14.31 | 0.25 | 1.669 / 19.4 | element 2, asphere |
| 4 | 13.137 | 0.585 | air | asphere |
| 5 | infinity | -0.535 | air | stop |
| 6 | 1.949 | 0.777 | 1.544 / 56 | element 3, asphere |
| 7 | 17.711 | 0.638 | air | asphere |
| 8 | -4.054 | 0.35 | 1.582 / 30.2 | element 4, asphere |
| 9 | 4.942 | 0.051 | air | asphere |
| 10 | 2.001 | 0.439 | 1.669 / 19.4 | element 5, asphere |
| 11 | 4.561 | 2.067 | air | asphere |
| 12 | -1.78 | 0.25 | 1.544 / 56 | element 6, asphere |
| 13 | -3.311 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 1.382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.3707 | -1.9871E-03 | -5.8849E-03 | 5.7676E-03 | -1.7781E-03 | 0 | 0 | 0 |
| 2 | -56.004 | -1.5232E-02 | 8.835E-03 | -1.5429E-03 | -4.4313E-04 | 0 | 0 | 0 |
| 3 | -73.04 | 2.2823E-02 | -2.9243E-02 | 1.2193E-02 | -1.1327E-03 | 0 | 0 | 0 |
| 4 | 67.841 | 1.4159E-02 | -2.5729E-02 | 1.1329E-02 | -1.2038E-03 | 0 | 0 | 0 |
| 6 | -0.45668 | -4.4817E-02 | 6.0834E-02 | -3.2998E-02 | 1.0583E-02 | -1.8919E-03 | 0 | 0 |
| 7 | -88.908 | -2.8436E-02 | 1.0828E-01 | -9.1638E-02 | 3.0116E-02 | -3.7817E-03 | 0 | 0 |
| 8 | 1.2385 | 1.2412E-01 | 1.7237E-01 | -3.8425E-01 | 2.3238E-01 | -4.5781E-02 | 0 | 0 |
| 9 | -50.079 | -2.6667E-01 | 1.1622E+00 | -1.6015E+00 | 9.5291E-01 | -2.0176E-01 | 0 | 0 |
| 10 | -0.83632 | -4.1489E-01 | 8.1463E-01 | -7.9189E-01 | 3.5011E-01 | -1.3604E-02 | -2.3688E-02 | 0 |
| 11 | 12.212 | -6.5299E-02 | -2.6221E-02 | 2.2201E-01 | -2.4322E-01 | 1.2532E-01 | -3.0972E-02 | 0 |
| 12 | 0.2813 | -3.9636E-02 | -9.9926E-02 | 3.9452E-01 | -6.0131E-01 | 5.1126E-01 | -2.3185E-01 | 4.328E-02 |
| 13 | 2.4834 | -4.5088E-02 | -4.2732E-02 | 1.7967E-01 | -2.3387E-01 | 1.6134E-01 | -5.8165E-02 | 8.5595E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.02 | mm | 0.0321 | printed | TABLE-US-00027 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 16.27 | mm | 0.13 | printed | TABLE-US-00027 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.2 | mm | 0.0816 | printed | TABLE-US-00027 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.96 | mm | 0.0317 | printed | TABLE-US-00027 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.77 | mm | 0.0302 | printed | TABLE-US-00027 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.98 | mm | 0.0398 | printed | TABLE-US-00027 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -7.51 | mm | 0.0601 | printed | TABLE-US-00027 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
