# Miniature camera lens, 4 elements, 7.3 mm, f/2.4

- lens: US9429735B2/embodiment-8
- source: US9429735B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.3
- f_number: 2.4
- half_field_deg: 17.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 7.3 mm at f/2.4, with a half field of 17.3 degrees.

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
- Half field: 17.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.334 | air | stop |
| 2 | 4.563 | 1.4 | 1.544 / 55.9 | element 1, asphere |
| 3 | -8.326 | 0.468 | air | asphere |
| 4 | -8.952 | 2.887 | 1.583 / 30.2 | element 2, asphere |
| 5 | 2.642 | 0.276 | air | asphere |
| 6 | 3.849 | 2.5 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.359 | 0.07 | air | asphere |
| 8 | -41.972 | 0.812 | 1.535 / 55.7 | element 4, asphere |
| 9 | 1.362 | 1 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 1.001 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.51165 | -7.689E-04 | -4.0815E-04 | -5.4608E-04 | 2.201E-04 | -8.1965E-05 | 0 |
| 3 | 11.038 | -1.0119E-02 | -2.0683E-04 | -1.1568E-04 | -2.0757E-04 | 3.2044E-05 | 0 |
| 4 | 0 | -2.2753E-02 | 1.5305E-03 | -6.1073E-04 | 9.9583E-05 | -8.6097E-05 | 2.7721E-05 |
| 5 | -2.442 | -1.4741E-02 | -7.817E-04 | 1.2752E-03 | -3.7267E-04 | 4.9137E-05 | -2.0988E-06 |
| 6 | -1 | -8.21E-03 | -3.6385E-03 | 8.192E-04 | 4.6765E-05 | -2.3011E-05 | 1.6689E-06 |
| 7 | -4.5448 | -1.9688E-02 | 3.4531E-03 | -6.3921E-04 | 9.0889E-05 | 6.9484E-06 | -1.606E-06 |
| 8 | 99 | -2.3209E-02 | -5.208E-03 | 2.9124E-03 | -4.1361E-04 | 1.686E-05 | 0 |
| 9 | -6.3815 | -3.4322E-02 | 5.481E-03 | -5.8763E-04 | 4.2409E-05 | -1.9443E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.3 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.63 | mm | 0.045 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.22 | mm | 0.0178 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.45 | mm | 0.0196 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 1.31 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 1.00267). The patent means something else, or the number was misread.
