# Miniature camera lens, 5 elements, 2.69 mm, f/2.65

- lens: US8736984B1/embodiment-5
- source: US8736984B1
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.69
- f_number: 2.65
- half_field_deg: 29.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing lens
assembly". It has 5 elements and 10 aspheric surfaces. The focal length is 2.69 mm at f/2.65, with a
half field of 29.5 degrees.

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
- Half field: 29.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.335 | 0.442 | 1.544 / 55.9 | element 1, asphere |
| 2 | 17.407 | 0.074 | air | asphere |
| 3 | infinity | 0.093 | air | stop |
| 4 | 2.376 | 0.22 | 1.64 / 23.3 | element 2, asphere |
| 5 | 1.107 | 0.113 | air | asphere |
| 6 | 3.084 | 0.541 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.238 | 0.141 | air | asphere |
| 8 | -0.966 | 0.36 | 1.64 / 23.3 | element 4, asphere |
| 9 | -1.229 | 0.126 | air | asphere |
| 10 | 7.272 | 0.551 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.037 | 0.3 | air | asphere |
| 12 | infinity | 0.2 | 1.517 / 64.2 |  |
| 13 | infinity | 0.239 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.37117 | -1.2314E-02 | 3.6489E-02 | 5.4296E-02 | -1.2933E-01 | 4.9301E-01 | -7.1684E-01 | 0 |
| 2 | -53.035 | -1.7358E-01 | 7.9441E-01 | -1.668E+00 | 2.0857E+00 | -4.0436E+00 | 5.309E+00 | 0 |
| 4 | -80.205 | -2.6986E-01 | -1.6659E+00 | 1.0381E+01 | -1.6659E+01 | -7.0086E+01 | 1.936E+02 | 0 |
| 5 | -8.1337 | -4.1368E-01 | 7.2117E-01 | -4.252E-01 | 2.5484E+00 | -1.6687E+01 | 2.8639E+01 | 0 |
| 6 | 11.801 | -2.9584E-01 | 1.841E-01 | -6.5961E-01 | 6.9006E+00 | -1.548E+01 | 1.5864E+01 | -6.3652E+00 |
| 7 | 0.26922 | -1.1855E-01 | -6.061E-01 | 1.0291E+00 | -7.7548E-01 | 9.0578E-01 | -3.098E-01 | 0 |
| 8 | -0.26842 | 1.8343E-01 | -1.5809E+00 | 3.8848E+00 | -5.4758E+00 | 1.0735E+00 | 5.5965E+00 | -4.9032E+00 |
| 9 | -0.7326 | -3.1414E-01 | 9.4158E-01 | -1.7772E+00 | 2.0374E+00 | -1.4172E+00 | -9.2227E-01 | 1.6034E+00 |
| 10 | -53.048 | -1.4638E+00 | 2.1267E+00 | -2.6721E+00 | 1.6052E+00 | -1.1513E+00 | 9.2937E-01 | -1.7254E+00 |
| 11 | -6.8779 | -4.4744E-01 | 5.7397E-01 | -6.0491E-01 | 4.1476E-01 | -1.8434E-01 | 4.6499E-02 | 4.788E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.69 | mm | 0.0108 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.63 | mm | 0.021 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.47 | mm | 0.0278 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.7 | mm | 0.051 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -15.15 | mm | 0.121 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: refractive indices,
  Abbe numbers, aspheric terms.
- **Corrected misprint:** the aspheric term A12 of surface 6 is -1.548E+01, not -1.548E+00; the
  power of ten is wrong in the patent. Traced with TrueRay, the light spots from the middle to the
  edge of the field are now 0.11, 0.34, 0.87, no light micrometers (rms radius); with the printed
  value they are 1.2, 9.7, 29, no light. No other single wrong digit, sign or power of ten in the
  table does as well, and the printed focal lengths don't depend on this value.
