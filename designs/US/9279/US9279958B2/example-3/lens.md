# Miniature camera lens, 6 elements, 2.877 mm

- lens: US9279958B2/example-3
- source: US9279958B2
- example: Example 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.877
- f_number: 2.5
- half_field_deg: 40.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus
equipped with the imaging lens". It has 6 elements and 12 aspheric surfaces. The focal length is
2.877 mm.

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
- Half field: 40.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -13.30588 | 1.0375 | 1.54488 / 54.87 | element 1, asphere |
| 2 | 5.49735 | 1.04346 | air | asphere |
| 3 | 5.11011 | 0.45002 | 1.63361 / 23.62 | element 2, asphere |
| 4 | 11.38629 | 1.19325 | air | asphere |
| 5 | infinity | 0.09999 | air | stop |
| 6 | 2.43155 | 0.7603 | 1.54488 / 54.87 | element 3, asphere |
| 7 | -2.81509 | 0.27471 | air | asphere |
| 8 | -3.40779 | 0.48301 | 1.63361 / 23.62 | element 4, asphere |
| 9 | 4.58893 | 0.51766 | air | asphere |
| 10 | -14.14949 | 1.4047 | 1.54488 / 54.87 | element 5, asphere |
| 11 | -0.86268 | 0.0888 | air | asphere |
| 12 | -65.63665 | 0.5969 | 1.54488 / 54.87 | element 6, asphere |
| 13 | 1.18343 | 0.63328 | air | asphere |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.56842 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A5 | A6 | A7 | A8 | A9 | A10 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.1651596 | 8.1869015E-02 | -1.4194832E-01 | 2.2795539E-01 | -2.4608709E-01 | 1.6374131E-01 | -6.7292794E-02 | 1.6732248E-02 |
| 2 | -0.22600841 | 4.2284207E-01 | -1.8636833E+00 | 4.7267987E+00 | -7.005433E+00 | 6.4074861E+00 | -3.6754795E+00 | 1.2842501E+00 |
| 3 | -1.97722268 | 9.2563714E-02 | -1.3408373E-02 | 1.818214E-01 | -8.834792E-01 | 1.6049699E+00 | -1.521287E+00 | 7.7889875E-01 |
| 4 | -1.50357459 | 5.4852516E-03 | 6.8174788E-01 | -2.3438815E+00 | 4.1757617E+00 | -4.3141847E+00 | 2.5085783E+00 | -7.2552914E-01 |
| 6 | 1.8139498 | 5.3266064E-02 | -5.473442E-01 | 4.0169225E+00 | -1.6902204E+01 | 4.3236231E+01 | -6.8951433E+01 | 6.664732E+01 |
| 7 | -6.9806389 | 2.945876E-01 | -4.4618258E+00 | 2.6539962E+01 | -9.0323065E+01 | 1.8887923E+02 | -2.4776719E+02 | 1.988193E+02 |
| 8 | 4.9382314 | 1.8976407E-01 | -3.5684033E+00 | 1.7736198E+01 | -5.1746828E+01 | 9.4080055E+01 | -1.0797748E+02 | 7.5799107E+01 |
| 9 | -2.0955538 | -1.9053123E-01 | 7.4769912E-01 | -2.5524348E+00 | 5.0190323E+00 | -5.8972497E+00 | 4.0108561E+00 | -1.2492521E+00 |
| 10 | -2.1571197 | 1.503957E-01 | -1.0685346E+00 | 3.5650966E+00 | -7.0946948E+00 | 9.0450186E+00 | -7.6606438E+00 | 4.2108612E+00 |
| 11 | -3.4304474 | 8.7864029E-01 | -5.5562991E+00 | 1.6263366E+01 | -2.9258887E+01 | 3.4166043E+01 | -2.5948413E+01 | 1.2375761E+01 |
| 12 | -8.0726114 | 1.0507833E+00 | -3.8021179E+00 | 6.9037833E+00 | -7.9702054E+00 | 6.0090808E+00 | -2.9278505E+00 | 8.9104876E-01 |
| 13 | -6.5805058 | 5.5650876E-01 | -2.1385682E+00 | 3.6908592E+00 | -3.8765732E+00 | 2.6172151E+00 | -1.1374227E+00 | 3.0774049E-01 |

| surface | A11 | A12 |
|---|---|---|
| 1 | -2.3093768E-03 | 1.3568121E-04 |
| 2 | -2.4861025E-01 | 2.0338247E-02 |
| 3 | -2.0596374E-01 | 2.2941069E-02 |
| 4 | 4.9803772E-02 | 1.468177E-02 |
| 6 | -3.5586778E+01 | 7.9720118E+00 |
| 7 | -8.9265223E+01 | 1.7166674E+01 |
| 8 | -2.9568479E+01 | 4.9288468E+00 |
| 9 | -6.7123134E-02 | 1.1082911E-01 |
| 10 | -1.3701852E+00 | 1.9890102E-01 |
| 11 | -3.3703299E+00 | 3.9998737E-01 |
| 12 | -1.547378E-01 | 1.1749302E-02 |
| 13 | -4.7182338E-02 | 3.1269237E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.877 | mm | 0.0115 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 1.531 | mm | 0.00612 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
