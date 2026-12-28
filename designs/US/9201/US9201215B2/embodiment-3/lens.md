# Miniature camera lens, 5 elements, 2.92 mm, f/2.15

- lens: US9201215B2/embodiment-3
- source: US9201215B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 2.15
- half_field_deg: 37.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.92 mm at f/2.15, with a
half field of 37.5 degrees.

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
- Half field: 37.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.207 | air | stop |
| 2 | 1.073 | 0.524 | 1.544 / 55.9 | element 1, asphere |
| 3 | 12.105 | 0.05 | air | asphere |
| 4 | -3.532 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | -9.947 | 0.311 | air | asphere |
| 6 | -27.23 | 0.234 | 1.639 / 23.5 | element 3, asphere |
| 7 | -41.205 | 0.206 | air | asphere |
| 8 | -1.752 | 0.292 | 1.639 / 23.5 | element 4, asphere |
| 9 | -2.656 | 0.048 | air | asphere |
| 10 | 1.652 | 0.752 | 1.535 / 55.7 | element 5, asphere |
| 11 | 1.269 | 0.4 | air | asphere |
| 12 | infinity | 0.175 | 1.517 / 64.2 |  |
| 13 | infinity | 0.238 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.088272 | -8.1711E-02 | 5.9135E-01 | -4.0572E+00 | 1.2085E+01 | -1.8549E+01 | 9.5583E+00 | 0 |
| 3 | 7.8704 | -1.2896E-01 | -2.1986E+00 | 1.2989E+01 | -3.7566E+01 | 5.3869E+01 | -3.0556E+01 | 0 |
| 4 | 3.9137 | -2.1753E-02 | -5.1918E-01 | 7.8898E+00 | -2.8153E+01 | 4.6997E+01 | -2.8505E+01 | 0 |
| 5 | 8.2538 | 9.8605E-02 | 7.514E-01 | -3.4001E-01 | 9.3291E-01 | -7.3588E+00 | 1.3144E+01 | 0 |
| 6 | 10 | -2.9205E-01 | -6.8458E-01 | -8.0504E+00 | 7.5892E+01 | -2.714E+02 | 4.5361E+02 | -2.9424E+02 |
| 7 | 10 | 3.0676E-01 | -3.0025E+00 | 3.5689E+00 | 7.7655E+00 | -3.2378E+01 | 4.3118E+01 | -1.9896E+01 |
| 8 | -10 | 1.5765E+00 | -4.9597E+00 | 7.3322E+00 | -7.4256E+00 | 4.7779E+00 | -1.5686E+00 | 1.8976E-01 |
| 9 | 1.8259 | 9.0316E-01 | -1.7497E+00 | 1.3975E+00 | -2.4313E-01 | -3.6326E-01 | 2.4485E-01 | -4.8115E-02 |
| 10 | -2.2506 | -6.1169E-01 | 3.0758E-01 | 3.8038E-02 | -7.6126E-02 | 1.9385E-02 | 3.98E-04 | -5.2021E-04 |
| 11 | -4.8588 | -2.915E-01 | 2.7772E-01 | -2.4535E-01 | 1.4744E-01 | -5.4536E-02 | 1.0885E-02 | -8.797E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.13 | mm | 0.017 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -8.69 | mm | 0.0695 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -126.47 | mm | 1.01 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -9.22 | mm | 0.0738 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -32.43 | mm | 0.259 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
