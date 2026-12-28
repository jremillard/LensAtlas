# Miniature camera lens, 5 elements, 2.85 mm, f/2.38

- lens: US9411134B1/embodiment-1
- source: US9411134B1
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.85
- f_number: 2.38
- half_field_deg: 38.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging lens
assembly, image capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 2.85 mm at f/2.38, with a half field of 38.1 degrees.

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
- Half field: 38.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.104 | air | stop |
| 2 | 1.201 | 0.2 | 1.634 / 23.8 | element 1, asphere |
| 3 | 1.074 | 0.084 | air | asphere |
| 4 | 1.929 | 0.469 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.754 | 0.03 | air | asphere |
| 6 | 8.87 | 0.24 | 1.634 / 23.8 | element 3, asphere |
| 7 | 2.472 | 0.449 | air | asphere |
| 8 | -1.081 | 0.46 | 1.634 / 23.8 | element 4, asphere |
| 9 | -1.924 | 0.03 | air | asphere |
| 10 | 1.145 | 0.759 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.31 | 0.6 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.7812 | 2.4356E-02 | -1.2956E-01 | -1.2907E+00 | 1.8998E+00 | -2.0658E+00 | 3.6984E-10 | -8.1921E-11 |
| 3 | -3.1534 | 1.0301E-02 | -5.5806E-02 | -1.0913E+00 | 2.4914E-01 | -5.8373E-01 | -4.0036E-09 | -1.0047E-09 |
| 4 | -11.041 | 4.6221E-02 | 3.2843E-01 | -8.1667E-01 | 6.4091E-01 | 4.8181E-01 | -8.9488E-01 | -1.1058E-08 |
| 5 | -6.1364 | -2.7699E-01 | -9.4722E-02 | 1.8323E+00 | 1.2848E+00 | -2.5858E+01 | 6.3397E+01 | -4.673E+01 |
| 6 | -1 | -1.8494E-01 | 1.812E-02 | 5.4499E-01 | -1.4629E+00 | 2.098E+00 | -1.5004E+00 | -1.6517E-08 |
| 7 | -7.0093 | -1.5008E-02 | -1.0619E-01 | -5.1237E-01 | 1.2096E+00 | -1.015E+00 | 1.9554E-01 | 4.279E-08 |
| 8 | -12.245 | -3.6623E-01 | 1.9279E+00 | -1.145E+01 | 4.1045E+01 | -8.3254E+01 | 8.5042E+01 | -3.3919E+01 |
| 9 | -1.323 | -3.7425E-02 | -6.4007E-02 | -4.2644E-01 | 2.6489E+00 | -4.5272E+00 | 3.2597E+00 | -8.5304E-01 |
| 10 | -10.442 | 3.2021E-02 | -7.6764E-01 | 1.4524E+00 | -1.4337E+00 | 8.3083E-01 | -2.7685E-01 | 4.0936E-02 |
| 11 | -1.9561 | -1.8302E-01 | 2.0575E-02 | 4.7751E-02 | -3.6811E-02 | 1.2278E-02 | -2.0823E-03 | 1.4127E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.85 | mm | 0.0114 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -41.73 | mm | 0.334 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.77 | mm | 0.0142 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.94 | mm | 0.0395 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.52 | mm | 0.0522 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element1` (calculated -41.1851): very weak meniscus element (printed -41.73,
  calc -41.19); rounded radii and indices.
