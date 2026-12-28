# Wide-angle lens, 6 elements, 1.81 mm, f/2.52

- lens: US11106012B2/embodiment-8
- source: US11106012B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.81
- f_number: 2.52
- half_field_deg: 70
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Optical lens assembly, imaging
apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length is
1.81 mm at f/2.52, with a half field of 70 degrees.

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
- Half field: 70.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -3.34 | 0.857 | 1.544 / 56 | element 1, asphere |
| 2 | 27.747 | 0.713 | air | asphere |
| 3 | -15.282 | 0.396 | 1.639 / 23.5 | element 2, asphere |
| 4 | -100 | 0.006 | air | asphere |
| 5 | infinity | 0.039 | air | stop |
| 6 | 2.492 | 0.536 | 1.544 / 56 | element 3, asphere |
| 7 | -1.342 | -0.042 | air | asphere |
| 8 | infinity | 0.279 | air |  |
| 9 | 3.172 | 0.2 | 1.669 / 19.5 | element 4, asphere |
| 10 | 1.752 | 0.496 | air | asphere |
| 11 | -1.896 | 0.895 | 1.544 / 56 | element 5, asphere |
| 12 | -0.705 | 0.03 | air | asphere |
| 13 | 1.115 | 0.3 | 1.669 / 19.5 | element 6, asphere |
| 14 | 0.548 | 0.4 | air | asphere |
| 15 | infinity | 0.145 | 1.517 / 64.2 |  |
| 16 | infinity | 0.432 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.9066 | 1.4074E-01 | -6.5643E-02 | 2.9421E-02 | -9.3209E-03 | 1.9287E-03 | -2.3073E-04 | 1.1992E-05 |
| 2 | -90 | 2.0596E-01 | 7.2316E-02 | -3.7682E-01 | 8.098E-01 | -8.4726E-01 | 4.9207E-01 | -1.1331E-01 |
| 3 | 90 | -5.2914E-02 | -2.1151E-01 | 2.7585E-01 | 9.8525E-01 | -9.0431E+00 | 2.0981E+01 | -1.6638E+01 |
| 4 | 90 | 6.8922E-03 | -2.7346E-01 | 1.3709E+00 | -1.5367E+01 | 1.0196E+02 | -3.2451E+02 | 4.0124E+02 |
| 6 | 12.038 | -2.9422E-02 | -2.2391E-01 | -1.995E+00 | 1.4573E+01 | -6.0728E+01 | 1.2821E+02 | -1.1974E+02 |
| 7 | -0.10778 | 2.2538E-02 | -1.4149E-01 | 2.329E-01 | 2.1332E+00 | -1.504E+01 | 3.1405E+01 | -2.424E+01 |
| 9 | -5.4449 | -2.5997E-01 | -1.5675E-01 | 2.5223E-01 | 3.8222E-01 | -2.3973E+00 | 3.0966E+00 | -1.6189E+00 |
| 10 | -1.3521 | -1.7431E-01 | -1.7022E-01 | 6.9699E-01 | -1.0485E+00 | 8.423E-01 | -3.4848E-01 | 5.7509E-02 |
| 11 | 0.52935 | 2.108E-01 | -2.6321E-01 | 4.3433E-01 | -3.881E-01 | 1.9447E-01 | -5.1441E-02 | 5.7623E-03 |
| 12 | -1.4978 | 3.5411E-01 | -6.6233E-01 | 6.5807E-01 | -3.3433E-01 | 8.4745E-02 | -7.9801E-03 | -1.5523E-04 |
| 13 | -17.155 | -4.4889E-02 | -2.6792E-01 | 2.9565E-01 | -1.613E-01 | 4.8166E-02 | -7.315E-03 | 4.4014E-04 |
| 14 | -4.774 | -1.5287E-01 | 5.5309E-02 | -6.5822E-03 | -4.0621E-03 | 1.8735E-03 | -3.2444E-04 | 2.1145E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.81 | mm | 0.00724 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -5.43 | mm | 0.0434 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -28.3 | mm | 0.226 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.69 | mm | 0.0135 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -6.2 | mm | 0.051 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 1.63 | mm | 0.013 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.04 | mm | 0.0163 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
