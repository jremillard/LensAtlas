# Miniature camera lens, 6 elements, 8.03 mm, f/1.56

- lens: US10782505B2/embodiment-10
- source: US10782505B2
- example: Embodiment 10, TABLE-US-00036 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.03
- f_number: 1.56
- half_field_deg: 20.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 8.03 mm at f/1.56, with a half field of 20.7 degrees.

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
- Half field: 20.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -1.217 | air | stop |
| 2 | 3.169 | 2.16 | 1.545 / 56 | element 1, asphere |
| 3 | 45.693 | 0.188 | air | asphere |
| 4 | 8.228 | 0.845 | 1.545 / 56 | element 2, asphere |
| 5 | -36.758 | 0.025 | air | asphere |
| 6 | 115.379 | 0.23 | 1.688 / 18.7 | element 3, asphere |
| 7 | 5.264 | 0.8 | air | asphere |
| 8 | -5.245 | 0.453 | 1.544 / 56 | element 4, asphere |
| 9 | -5.179 | 0.156 | air | asphere |
| 10 | -11.155 | 1.937 | 1.688 / 18.7 | element 5, asphere |
| 11 | -11.388 | 0.224 | air | asphere |
| 12 | -49.637 | 1.68 | 1.544 / 56 | element 6, asphere |
| 13 | 5.107 | 0.386 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.285 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.33226 | 3.3189E-04 | 2.9693E-04 | -1.3109E-04 | 3.3812E-05 | -4.3967E-06 | 2.0982E-07 | 0 |
| 3 | 90 | 3.09E-03 | -1.9967E-03 | 4.0856E-04 | -1.5245E-05 | -7.3732E-06 | 1.0264E-06 | 0 |
| 4 | -4.4249 | 2.003E-03 | -3.1375E-03 | 1.0737E-04 | 1.8556E-04 | -4.189E-05 | 3.7169E-06 | 0 |
| 5 | 89.524 | 1.5642E-02 | -2.0561E-02 | 9.8677E-03 | -2.4715E-03 | 3.1306E-04 | -1.5144E-05 | 0 |
| 6 | -61.72 | 2.257E-02 | -1.1594E-02 | 3.985E-03 | -3.4516E-04 | -8.9432E-05 | 1.2678E-05 | 0 |
| 7 | -33.431 | 4.0116E-02 | -9.3848E-03 | 3.1615E-03 | -7.2844E-04 | 1.6595E-04 | 0 | 0 |
| 8 | 3.3852 | 2.2221E-03 | 8.7451E-03 | -6.002E-03 | 1.8919E-03 | -1.8817E-04 | 1.6752E-05 | 0 |
| 9 | 6.1686 | -1.7671E-03 | 2.0013E-02 | -1.6699E-02 | 6.2696E-03 | -1.1303E-03 | 9.0933E-05 | 0 |
| 10 | 7.1825 | -1.7538E-02 | 1.0347E-02 | -1.0916E-02 | 4.0087E-03 | -8.0245E-04 | 6.3826E-05 | 0 |
| 11 | -2.7193 | -2.3003E-02 | 1.2105E-02 | -5.1202E-03 | 1.1759E-03 | -1.5754E-04 | 1.1599E-05 | -3.4148E-07 |
| 12 | -8.0953 | -3.8915E-02 | 1.9375E-02 | -6.8476E-03 | 1.4684E-03 | -1.9241E-04 | 1.4558E-05 | -4.7839E-07 |
| 13 | -26.636 | -2.6972E-03 | -8.8776E-04 | 4.8839E-04 | -1.1693E-04 | 1.5001E-05 | -1.0124E-06 | 2.8425E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.03 | mm | 0.0321 | printed | TABLE-US-00036 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 6.14 | mm | 0.0491 | printed | TABLE-US-00036 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 12.43 | mm | 0.0994 | printed | TABLE-US-00036 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.02 | mm | 0.0642 | printed | TABLE-US-00036 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 221.16 | mm | 1.77 | printed | TABLE-US-00036 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 331.46 | mm | 2.65 | printed | TABLE-US-00036 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.42 | mm | 0.0674 | printed | TABLE-US-00036 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- The blank cells of the A16 row are lost in the patent text; surfaces 11, 12, 13 were found from
  the sharpness of the image.
