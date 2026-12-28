# Wide-angle lens, 6 elements, 1.51 mm, f/2.44

- lens: US11822058B2/example-1
- source: US11822058B2
- example: Example 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.51
- f_number: 2.44
- half_field_deg: 74.9
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by TOKYO VISIONARY OPTICS CO., LTD. from the patent "Imaging lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.51 mm at f/2.44, with a half field of 74.9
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
- Half field: 74.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2965 | 1.544 / 55.93 | element 1, asphere |
| 2 | 0.8439 | 0.4986 | air | asphere |
| 3 | 23.521 | 0.2113 | 1.671 / 19.24 | element 2, asphere |
| 4 | -13.5835 | 0.0099 | air | asphere |
| 5 | infinity | 0.0162 | air | stop |
| 6 | -454.0527 | 0.41 | 1.535 / 55.69 | element 3, asphere |
| 7 | -1.172 | 0.02 | air | asphere |
| 8 | 1.6368 | 0.5863 | 1.544 / 55.93 | element 4, asphere |
| 9 | -1.5977 | 0.1345 | air | asphere |
| 10 | -1.5211 | 0.3179 | 1.661 / 20.37 | element 5, asphere |
| 11 | 12.9797 | 0.2514 | air | asphere |
| 12 | 1.846 | 0.5399 | 1.535 / 55.69 | element 6, asphere |
| 13 | 1.8022 | 0.2 | air | asphere |
| 14 | infinity | 0.11 | 1.517 / 64.2 |  |
| 15 | infinity | 0.6032 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.451649E-02 | -4.17504E-03 | 5.196115E-03 | -1.266216E-03 | -3.977811E-03 | 3.468831E-03 | -7.622475E-04 |
| 2 | 0 | 8.076241E-02 | 8.080015E-01 | -2.39709E+00 | 2.75474E+00 | 1.990203E+01 | -4.17964E+01 | -1.582544E+01 |
| 3 | 0 | -8.789706E-01 | -2.210783E+00 | 7.390808E+00 | -1.205394E+01 | -2.328998E+01 | 8.983577E+01 | 6.051289E+01 |
| 4 | 0 | -4.551724E-01 | -5.059716E-01 | -7.874408E-02 | 2.139074E+01 | -6.612154E+01 | -3.725776E+01 | 3.631082E+02 |
| 6 | 0 | 4.616579E-01 | 3.347414E-01 | -1.443685E+00 | -1.270886E+00 | 9.819865E+00 | 2.201802E+00 | -2.227086E+01 |
| 7 | 0 | 7.363679E-02 | -1.21112E-01 | 1.476578E+00 | -3.350538E+00 | 8.608011E-01 | 1.538152E+00 | 1.361522E+01 |
| 8 | 0 | -3.135213E-02 | 1.492622E-01 | -5.94315E-01 | 9.901759E-01 | -4.002359E-01 | -6.400555E-02 | 3.3E-01 |
| 9 | 0 | -1.848025E-01 | 2.329788E-01 | 2.821754E-01 | -4.184566E-01 | 1.387003E-01 | 1.123875E-01 | 2.459459E-01 |
| 10 | 0 | -1.269748E-01 | 8.026448E-02 | -4.213837E-01 | 9.49198E-01 | -7.996289E-01 | -3.362293E-01 | -1.932866E-01 |
| 11 | 0 | 1.542528E-01 | 1.289231E-01 | -1.025661E-01 | -6.16869E-02 | -6.348498E-02 | 7.15238E-02 | 3.59839E-02 |
| 12 | 0 | -3.228909E-01 | 2.021077E-01 | -9.852645E-02 | 6.143182E-02 | -4.082142E-02 | 1.83076E-03 | 4.603349E-03 |
| 13 | 0 | -2.596074E-01 | 9.503581E-02 | -3.118325E-02 | 5.480682E-03 | -1.922936E-03 | 8.650699E-05 | 2.420641E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.51 | mm | 0.00604 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 74.9 deg | 1.81 | mm | 0.0362 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
