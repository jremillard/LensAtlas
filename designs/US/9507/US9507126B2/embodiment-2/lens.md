# Miniature camera lens, 6 elements, 4.57 mm, f/1.62

- lens: US9507126B2/embodiment-2
- source: US9507126B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: 1.62
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.57 mm at f/1.62, with a half field of 33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.436 | 0.867 | 1.544 / 55.9 | element 1, asphere |
| 2 | 8.894 | 0.111 | air | asphere |
| 3 | infinity | -0.061 | air | stop |
| 4 | 2.405 | 0.246 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.528 | 0.298 | air | asphere |
| 6 | 3.47 | 0.977 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.513 | 0.439 | air | asphere |
| 8 | -1.266 | 0.34 | 1.639 / 23.5 | element 4, asphere |
| 9 | -1.412 | 0.03 | air | asphere |
| 10 | 2.878 | 0.449 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.584 | 0.568 | air | asphere |
| 12 | -94.848 | 0.806 | 1.544 / 55.9 | element 6, asphere |
| 13 | 3.421 | 0.4 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.235 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.76484 | 5.6894E-03 | -2.6939E-02 | 2.8772E-02 | -1.9781E-02 | 6.574E-03 | -9.0366E-04 | 0 |
| 2 | 29.658 | 3.9496E-02 | -1.1252E-01 | 8.6642E-02 | -3.6385E-02 | 8.3999E-03 | -9.7086E-04 | 0 |
| 4 | -24.704 | 1.2844E-01 | -3.5147E-01 | 3.3822E-01 | -1.7584E-01 | 5.1405E-02 | -6.8829E-03 | 0 |
| 5 | -8.5801 | 1.4781E-01 | -3.3751E-01 | 3.4616E-01 | -2.0178E-01 | 6.5817E-02 | -9.0148E-03 | 0 |
| 6 | -52.329 | 1.2804E-01 | -2.1605E-01 | 2.0304E-01 | -1.3564E-01 | 4.8501E-02 | -6.5029E-03 | 0 |
| 7 | -74.875 | -1.2271E-01 | 9.5305E-02 | -1.2029E-01 | 9.5949E-02 | -4.656E-02 | 1.2717E-02 | -1.5192E-03 |
| 8 | -1.0402 | 1.6034E-01 | -2.2014E-01 | 1.9561E-01 | -9.0543E-02 | 2.0693E-02 | -1.8289E-03 | 0 |
| 9 | -9.2152 | -9.4291E-02 | 3.431E-02 | 5.2099E-03 | -8.8832E-04 | -3.0383E-03 | 8.4999E-04 | 0 |
| 10 | -2.6554 | 1.1328E-03 | -1.0129E-01 | 7.9615E-02 | -3.944E-02 | 8.7214E-03 | -6.1908E-04 | 0 |
| 11 | -37.048 | 9.7336E-02 | -9.5679E-02 | 4.4899E-02 | -1.3023E-02 | 2.1339E-03 | -1.5192E-04 | 0 |
| 12 | -90 | -9.0959E-02 | 6.5105E-02 | -4.0714E-02 | 2.1249E-02 | -6.7756E-03 | 1.1117E-03 | -7.3151E-05 |
| 13 | -0.053282 | -8.2904E-02 | 3.1201E-02 | -1.0878E-02 | 2.5068E-03 | -3.4946E-04 | 2.5955E-05 | -7.765E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.89 | mm | 0.0471 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -7.37 | mm | 0.059 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 3.77 | mm | 0.0302 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -210.84 | mm | 1.69 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -100.7 | mm | 0.806 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.05 | mm | 0.0484 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- **Doubtful value** `f_element4` (calculated -208.091): nearly powerless element (printed -210.84,
  calc -208.09); rounding of the printed radii accounts for it.
