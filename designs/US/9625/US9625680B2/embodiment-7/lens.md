# Wide-angle lens, 5 elements, 2.63 mm, f/2.45

- lens: US9625680B2/embodiment-7
- source: US9625680B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.63
- f_number: 2.45
- half_field_deg: 46.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing apparatus and electronic device". It has 5 elements and 10 aspheric
surfaces. The focal length is 2.63 mm at f/2.45, with a half field of 46.8 degrees.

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
- Half field: 46.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.038 | air | stop |
| 2 | 2.202 | 0.393 | 1.544 / 55.9 | element 1, asphere |
| 3 | 30.913 | 0.252 | air | asphere |
| 4 | -10.024 | 0.449 | 1.544 / 55.9 | element 2, asphere |
| 5 | -1.355 | 0.134 | air | asphere |
| 6 | -0.625 | 0.558 | 1.514 / 56.8 | element 3, asphere |
| 7 | -0.925 | 0.05 | air | asphere |
| 8 | -1.457 | 0.283 | 1.64 / 23.3 | element 4, asphere |
| 9 | -2.901 | 0.05 | air | asphere |
| 10 | 0.952 | 0.65 | 1.544 / 55.9 | element 5, asphere |
| 11 | 1.249 | 0.9 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.281 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.4327 | -4.0079E-02 | 6.3218E-01 | -2.4009E+01 | 2.6905E+02 | -1.4551E+03 | 3.8033E+03 | -3.8582E+03 |
| 3 | -1 | -1.9236E-01 | 9.0679E-02 | -3.6249E+00 | 2.0269E+01 | -7.1546E+01 | 1.3512E+02 | -1.0578E+02 |
| 4 | 5 | -7.0399E-02 | -1.6038E+00 | 4.2459E+00 | -1.3819E+01 | 8.66E+00 | 8.9198E+00 | 0 |
| 5 | -7.9032 | 1.2121E-01 | -2.8824E+00 | 1.3882E+01 | -4.2953E+01 | 7.5287E+01 | -7.0845E+01 | 2.7729E+01 |
| 6 | -3.561 | -3.3073E-01 | -1.3284E-01 | 1.787E+00 | 1.031E+00 | -7.6744E+00 | 7.6881E+00 | -2.4823E+00 |
| 7 | -0.5069 | -2.902E+00 | 1.3916E+01 | -3.6756E+01 | 5.8119E+01 | -5.2249E+01 | 2.4546E+01 | -4.713E+00 |
| 8 | -1 | -3.3078E+00 | 1.1967E+01 | -2.4227E+01 | 2.8718E+01 | -1.9432E+01 | 6.9961E+00 | -1.0804E+00 |
| 9 | -9.7752 | -1.1959E+00 | 2.801E+00 | -3.8205E+00 | 3.0807E+00 | -1.4112E+00 | 3.4412E-01 | -3.5489E-02 |
| 10 | -10.098 | 1.8388E-01 | -2.0655E-01 | 9.9153E-02 | -2.5501E-02 | 3.4152E-03 | -1.8707E-04 | 0 |
| 11 | -4.2747 | 6.0747E-02 | -7.5716E-02 | 3.1635E-02 | -6.6902E-03 | 7.1233E-04 | -3.0511E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.63 | mm | 0.0105 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.34 | mm | 0.0347 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 2.83 | mm | 0.0226 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -10.17 | mm | 0.0814 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.96 | mm | 0.0397 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.16 | mm | 0.0333 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
