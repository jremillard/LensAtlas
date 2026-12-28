# Wide-angle lens, 6 elements, 1.54 mm, f/2.29

- lens: US9606327B2/embodiment-4
- source: US9606327B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.54
- f_number: 2.29
- half_field_deg: 60
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Lens system, image capturing unit
and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is 1.54 mm at
f/2.29, with a half field of 60 degrees.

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
- Half field: 60.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 50 | 0.24 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.181 | 0.293 | air | asphere |
| 3 | infinity | 0.01 | air | stop |
| 4 | 2.639 | 0.22 | 1.639 / 23.5 | element 2, asphere |
| 5 | 2.774 | 0.051 | air | asphere |
| 6 | -4.127 | 0.465 | 1.544 / 55.9 | element 3, asphere |
| 7 | -0.956 | 0.035 | air | asphere |
| 8 | 1.515 | 0.773 | 1.544 / 55.9 | element 4, asphere |
| 9 | -0.89 | 0.038 | air | asphere |
| 10 | -0.668 | 0.27 | 1.639 / 23.5 | element 5, asphere |
| 11 | -2.156 | 0.313 | air | asphere |
| 12 | 1.328 | 0.37 | 1.639 / 23.5 | element 6, asphere |
| 13 | 0.975 | 0.35 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.358 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -49.011 | 5.6109E-01 | -1.1316E+00 | 2.091E+00 | -2.4154E+00 | 1.4816E+00 | -3.3837E-01 | 0 |
| 2 | -20.621 | 2.3911E+00 | -8.0896E+00 | 2.8735E+01 | -4.2951E+01 | 0 | 0 | 0 |
| 4 | -48.339 | -3.57E-01 | -5.7842E+00 | 2.1503E+01 | -7.6304E+01 | 0 | 0 | 0 |
| 5 | -64.255 | 2.9359E-01 | -3.8064E+00 | 3.6669E+00 | 1.5649E+01 | -6.0684E+01 | 0 | 0 |
| 6 | -50.113 | 7.1587E-01 | -9.8477E-01 | 4.7254E+00 | -1.1835E+01 | 8.9285E+00 | 0 | 0 |
| 7 | -1.007 | -1.166E+00 | 8.6446E+00 | -3.9024E+01 | 9.5133E+01 | -8.2021E+01 | 0 | 0 |
| 8 | -51.447 | 3.9804E-01 | -9.2296E-01 | 1.3404E+00 | -6.0566E-01 | 0 | 0 | 0 |
| 9 | -0.15388 | 1.9103E+00 | -6.9733E+00 | 1.3533E+01 | -1.3302E+01 | 6.0578E+00 | 0 | 0 |
| 10 | -5.7723 | 1.8678E+00 | -7.0614E+00 | 1.3428E+01 | -1.6175E+01 | 1.1544E+01 | -3.5418E+00 | 0 |
| 11 | -89.272 | 9.6266E-01 | -1.2389E+00 | 4.3373E-01 | 4.3077E-01 | -4.4103E-01 | 1.1234E-01 | 0 |
| 12 | -2.3149 | -3.0656E-01 | -1.475E-01 | 3.886E-01 | -1.3541E-01 | -1.205E-01 | 1.0542E-01 | -2.2817E-02 |
| 13 | -1.297 | -4.6798E-01 | 2.5699E-01 | -6.2075E-02 | -2.7441E-02 | 2.7972E-02 | -9.7056E-03 | 1.3088E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.54 | mm | 0.00616 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.23 | mm | 0.0178 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 51.87 | mm | 0.415 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.17 | mm | 0.0174 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.16 | mm | 0.00928 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.63 | mm | 0.013 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -9.69 | mm | 0.0775 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
