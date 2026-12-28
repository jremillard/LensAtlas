# Wide-angle lens, 5 elements, 1.11 mm, f/2

- lens: US8736980B2/embodiment-3
- source: US8736980B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.11
- f_number: 2
- half_field_deg: 53.7
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Largan Precision Co., Ltd. from the patent "Imaging lens assembly". It has 5
elements and 10 aspheric surfaces. The focal length is 1.11 mm at f/2, with a half field of 53.7
degrees.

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
- Half field: 53.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.891 | 0.538 | 1.544 / 55.9 | element 1, asphere |
| 2 | -2.278 | 0.272 | air | asphere |
| 3 | -1.626 | 0.323 | 1.544 / 55.9 | element 2, asphere |
| 4 | -1.274 | -0.038 | air | asphere |
| 5 | infinity | 0.068 | air | stop |
| 6 | 1.828 | 0.842 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.495 | 0.084 | air | asphere |
| 8 | -0.236 | 0.23 | 1.634 / 23.8 | element 4, asphere |
| 9 | -0.881 | 0.03 | air | asphere |
| 10 | 0.384 | 0.422 | 1.535 / 56.3 | element 5, asphere |
| 11 | 0.911 | 0.4 | air | asphere |
| 12 | infinity | 0.145 | 1.517 / 64.2 |  |
| 13 | infinity | 0.153 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -20 | 1.5399E-01 | -5.0252E-02 | -1.7731E-02 | 4.9081E-02 | -2.8043E-02 | 5.9558E-03 | 0 |
| 2 | -20 | 6.2635E-01 | -1.011E+00 | 1.6824E+00 | -1.0369E+00 | -1.2972E-01 | 7.8672E-01 | 0 |
| 3 | -19.968 | -2.0882E-01 | -3.5864E+00 | 2.8874E+01 | -1.1994E+02 | 1.8703E+02 | 1.8214E-06 | 0 |
| 4 | -9.3476 | -8.0758E-01 | -3.9612E-01 | 8.9836E+00 | -4.8878E+01 | 1.9727E+02 | -1.6096E-08 | 0 |
| 6 | 1.2367 | -5.0412E-01 | 4.3618E+00 | -9.2994E+01 | 7.8314E+02 | -3.3211E+03 | 5.7411E+03 | 0 |
| 7 | -8.6142 | -4.8339E+00 | 2.0562E+01 | -6.76E+01 | 1.3588E+02 | -1.5482E+02 | 8.4439E+01 | 0 |
| 8 | -3.4376 | -5.1726E+00 | 3.9173E+01 | -1.6292E+02 | 3.6999E+02 | -4.1555E+02 | 1.6685E+02 | 0 |
| 9 | -0.018398 | -1.1448E+00 | 1.436E+01 | -4.5494E+01 | 8.0531E+01 | -7.6798E+01 | 3.0947E+01 | 0 |
| 10 | -5.82 | 1.6813E-02 | -9.7903E-01 | 2.2584E+00 | -3.1104E+00 | 2.4671E+00 | -9.9623E-01 | 1.5897E-01 |
| 11 | -0.75331 | -4.3084E-01 | -5.009E-01 | 1.7184E+00 | -2.3444E+00 | 1.7026E+00 | -6.4944E-01 | 1.0221E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.11 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -40.05 | mm | 0.32 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 8.18 | mm | 0.0654 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.82 | mm | 0.00656 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.59 | mm | 0.006 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 0.97 | mm | 0.00776 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
