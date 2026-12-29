# Camera lens, 6 elements, 4.52 mm

- lens: US9453988B2/example-20
- source: US9453988B2
- example: Example 20, TABLE-US-00020 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.52
- f_number: 1.6
- half_field_deg: 36.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has 6
elements and 7 aspheric surfaces. The focal length is 4.52 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 36.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.6446 | 0.9 | 1.713 / 53.9 | element 1 |
| 2 | 3.6544 | 3.49698 | air |  |
| 3 | 11.777 | 3.2 | 1.883 / 40.8 | element 2 |
| 4 | -7.8662 | -0.1 | air |  |
| 5 | infinity | 1.3183 | air | stop |
| 6 | -100.0113 | 0.7 | 1.6336 / 23.6 | element 3, asphere |
| 7 | 3.826 | 0.5 | air | asphere |
| 8 | 12.8023 | 2.1 | 1.53114 / 55.4 | element 4, asphere |
| 9 | -4.2043 | 0.18 | air | asphere |
| 10 | 6.9458 | 2.3 | 1.53114 / 55.4 | element 5, asphere |
| 11 | -15.8253 | 0.8 | air | asphere |
| 12 | -7.1423 | 0.7 | 1.6336 / 23.6 | element 6, asphere |
| 13 | infinity | 0.05 | air |  |
| 14 | infinity | 1 | 1.5168 / 64.2 |  |
| 15 | infinity | 2.68157 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | 2.5444635E-03 | -3.6862842E-02 | -1.9252974E-03 | 9.3904882E-03 | -2.8052481E-03 | 2.6400828E-04 | 0 |
| 7 | -1 | -5.557383E-03 | -2.6237183E-02 | -1.3483351E-02 | 1.7887641E-02 | -5.9332666E-03 | 5.738973E-04 | 7.7273291E-05 |
| 8 | 0 | 0 | 3.8640978E-03 | 0 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 1.0410642E-02 | 0 | 0 | 0 | 0 | 0 |
| 10 | -1 | 6.4337595E-03 | -7.1379361E-03 | 1.1877928E-02 | -6.3239661E-03 | 1.4586679E-03 | -1.3168741E-04 | 0 |
| 11 | 0 | -3.5602284E-04 | -3.8071905E-03 | -1.9214366E-03 | 3.1669223E-03 | -1.2081021E-03 | 1.4524116E-04 | 0 |
| 12 | -1 | -8.0726145E-03 | 4.438904E-03 | -4.398812E-03 | 2.1650222E-03 | -7.6617337E-04 | 1.0781079E-04 | 0 |

| surface | A10 |
|---|---|
| 6 | 0 |
| 7 | -1.4400348E-05 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.52 | mm | 0.0181 | printed | TABLE-US-00020 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: conic constants.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
