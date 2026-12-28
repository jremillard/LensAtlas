# Wide-angle lens, 4 elements, 1.38 mm, f/2.25

- lens: US9784945B1/embodiment-2
- source: US9784945B1
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.38
- f_number: 2.25
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, image
capturing apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 1.38 mm at f/2.25, with a half field of 70 degrees.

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
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 47.15 | 0.55 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.499 | 0.948 | air | asphere |
| 3 | infinity | 0.055 | air | stop |
| 4 | 2.055 | 1.024 | 1.544 / 55.9 | element 2, asphere |
| 5 | -0.835 | 0.044 | air | asphere |
| 6 | -5.672 | 0.651 | 1.535 / 55.7 | element 3, asphere |
| 7 | -2.11 | 0.123 | air | asphere |
| 8 | 8.095 | 0.296 | 1.64 / 23.3 | element 4, asphere |
| 9 | 1.204 | 0.25 | air | asphere |
| 10 | infinity | 0.7 | 1.517 / 64.2 |  |
| 11 | infinity | 0.237 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | -90 | 3.7413E-01 | -3.8745E-01 | 3.4422E-01 | -2.0624E-01 | 6.1224E-02 | -6.8685E-03 |
| 2 | 0.81237 | 6.6908E-01 | 8.1893E-01 | -6.6003E+00 | 2.028E+01 | -3.0243E+01 | 1.6752E+01 |
| 4 | -57.134 | 5.3375E-01 | -3.2356E+00 | 1.0026E+01 | -2E+01 | 1.6183E+01 | 3.234E+00 |
| 5 | -0.22646 | 4.3573E-01 | -8.3562E-01 | 7.4905E-01 | -1.8309E-01 | 1.7362E-02 | 7.4138E-02 |
| 6 | 28.255 | 5.0337E-01 | -1.4952E+00 | 2.6564E+00 | -4.7845E+00 | 5.3801E+00 | -2.2292E+00 |
| 7 | 1.7871 | 3.4609E-01 | -5.9431E-01 | 1.214E+00 | -2.7372E+00 | 2.9997E+00 | -1.1349E+00 |
| 8 | -100 | -2.9813E-01 | -1.6253E-01 | -8.9866E-02 | 3.0785E-01 | 2.0619E-01 | -2.9431E-01 |
| 9 | -0.28089 | -3.366E-01 | -1.5686E-01 | 3.7843E-01 | -2.9888E-01 | 1.0991E-01 | -1.8209E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.38 | mm | 0.006 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.86 | mm | 0.0229 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 1.25 | mm | 0.01 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.9 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.25 | mm | 0.018 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
