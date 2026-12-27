# Miniature camera lens, 5 elements, 3.44 mm, f/2.26

- lens: US9482844B2/embodiment-7
- source: US9482844B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.44
- f_number: 2.26
- half_field_deg: 39.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing device and electronic device". It has 5 elements and 10 aspheric surfaces. The focal
length is 3.44 mm at f/2.26, with a half field of 39.9 degrees.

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
- Half field: 39.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.26 | air | stop |
| 2 | 1.218 | 0.452 | 1.544 / 55.9 | element 1, asphere |
| 3 | 6.812 | 0.054 | air | asphere |
| 4 | 9.54 | 0.235 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.506 | 0.298 | air | asphere |
| 6 | 10.274 | 0.242 | 1.639 / 23.5 | element 3, asphere |
| 7 | 8.932 | 0.376 | air | asphere |
| 8 | -5.359 | 0.528 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.202 | 0.519 | air | asphere |
| 10 | -4.487 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.659 | 0.5 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.216 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.612 | 2.6037E-01 | -2.0987E-01 | 7.8515E-01 | -2.3401E+00 | 3.9429E+00 | -2.7413E+00 | 0 |
| 3 | -80.689 | -2.2597E-01 | 4.5349E-01 | 5.9915E-01 | -3.5241E+00 | 4.6213E+00 | -2.4808E+00 | 0 |
| 4 | 4.1044 | -3.6566E-01 | 1.2337E+00 | -1.3176E+00 | -2.2452E-01 | 7.41E-01 | 0 | 0 |
| 5 | -1.7157 | -1.0399E-01 | 5.9844E-01 | 1.7752E-01 | -1.944E+00 | 2.187E+00 | 0 | 0 |
| 6 | -48.917 | -3.5073E-01 | 1.324E-01 | 2.0124E-01 | -1.1827E+00 | 2.839E+00 | -2.1242E+00 | 0 |
| 7 | -1.6766 | -2.7484E-01 | 1.8222E-01 | -3.2545E-01 | 4.2051E-01 | -1.3897E-02 | -1.1186E-01 | 0 |
| 8 | 8 | 8.1778E-03 | 6.6365E-02 | -1.0852E-01 | 8.0889E-02 | -2.8617E-02 | 3.9209E-03 | 0 |
| 9 | -3.2627 | -2.2924E-02 | 3.8024E-03 | 1.646E-01 | -1.7589E-01 | 7.8769E-02 | -1.6936E-02 | 1.4337E-03 |
| 10 | 2.6229 | -1.9937E-01 | 1.7515E-01 | -8.0196E-02 | 2.4967E-02 | -5.0111E-03 | 5.7093E-04 | -2.7645E-05 |
| 11 | -11.789 | -1.3447E-01 | 8.1767E-02 | -3.7878E-02 | 1.1686E-02 | -2.3069E-03 | 2.5804E-04 | -1.214E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.44 | mm | 0.0138 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.65 | mm | 0.0212 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.39 | mm | 0.0431 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -115.16 | mm | 0.921 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.73 | mm | 0.0218 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.19 | mm | 0.0175 | printed | TABLE-US-00018 or the text next to it |
| bf | paraxial focus from the last surface with power |  | 1.46 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- **Doubtful values:** two independent ray tracers agree with each other but not with these: `bf`
  (calculated 0.917683). The patent means something else, or the number was misread.
