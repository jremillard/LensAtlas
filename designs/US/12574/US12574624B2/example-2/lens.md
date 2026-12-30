# Telephoto lens, 7 elements, 9.73 mm, f/3.475

- lens: US12574624B2/example-2
- source: US12574624B2
- example: Example 2, in text.md
- type: telephoto lens
- elements: 9
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.73
- f_number: 3.475
- half_field_deg: 13.005
- wavelength_um: 0.5876
- reading: AI

## Description

A telephoto lens by Samsung Electronics from a patent on folded telephoto lenses for telephones. It
has 7 elements and 8 aspheric surfaces. The focal length is 9.73 mm at f/3.475, with a half field of
13.005 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.005 degrees.
- Image: surface 18, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | sphere | infinity | 0 | air |  |
| 2 | even asphere | 2.89245 | 1.02176 | 1.5441 / 56.09 | element 1 |
| 3 | even asphere | -2.02593 | 0.19824 | air |  |
| 4 | even asphere | -3.1161 | 0.35 | 1.56717 / 37.4 | element 2 |
| 5 | even asphere | 1.95734 | 0.3 | air |  |
| 6 | even asphere | -89.71509 | 0.35 | 1.61554 / 25.8 | element 3 |
| 7 | even asphere | -14.92158 | 0.03 | air |  |
| 8 | even asphere | 10.00486 | 0.35 | 1.66074 / 20.38 | element 4 |
| 9 | even asphere | 12.59048 | 0.5 | air |  |
| 10 | sphere | infinity | 1.1 | 1.71736 / 29.5 | prism |
| 11 | sphere | infinity | -1.1 | mirror | element 5 |
| 12 | sphere | infinity | -0.5 | air |  |
| 13 | sphere | infinity | -2.45 | 1.497 / 81.61 | prism |
| 14 | sphere | infinity | 1.5 | mirror | element 6 |
| 15 | sphere | infinity | -1.5 | mirror | element 7 |
| 16 | sphere | infinity | 0 | air |  |
| 17 | sphere | infinity | -0.54571 | air | to the image |
| 18 | sphere | infinity |  |  | image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | -0.0515677 | -4.4607E-03 | -1.27769E-04 | -7.99375E-03 | 1.85932E-02 | -1.63235E-02 | 7.486E-03 | -1.46028E-03 | -4.05371E-05 | 4.21895E-05 |
| 3 | -26.598 | -5.6816E-02 | 4.51103E-02 | 4.75279E-02 | -7.51864E-02 | 3.06638E-02 | 9.61607E-03 | -1.19814E-02 | 3.39415E-03 | -2.42152E-04 |
| 4 | -99 | 2.1633E-01 | -1.19656E+00 | 3.20456E+00 | -4.96843E+00 | 4.93761E+00 | -3.19916E+00 | 1.3102E+00 | -3.08938E-01 | 3.21118E-02 |
| 5 | -13.1788 | 5.801E-01 | -2.16169E+00 | 3.99256E+00 | -3.62159E+00 | -4.52961E-01 | 4.90387E+00 | -5.21051E+00 | 2.42985E+00 | -4.37654E-01 |
| 6 | 99 | 1.35468E-01 | 1.88585E-01 | -3.06198E+00 | 7.40884E+00 | -8.9775E+00 | 6.67993E+00 | -3.31559E+00 | 1.06438E+00 | -1.66404E-01 |
| 7 | -99 | -8.05339E-01 | 5.91813E+00 | -2.30189E+01 | 5.35609E+01 | -7.8937E+01 | 7.56148E+01 | -4.61193E+01 | 1.63701E+01 | -2.57932E+00 |
| 8 | 69.8064 | -8.60973E-01 | 5.35525E+00 | -1.94061E+01 | 4.48818E+01 | -6.71722E+01 | 6.50696E+01 | -3.96161E+01 | 1.38395E+01 | -2.12182E+00 |
| 9 | 64.5717 | -7.66905E-02 | 2.41507E-01 | -3.7402E-01 | 4.49977E-01 | -5.9139E-01 | 7.09221E-01 | -5.85907E-01 | 2.75422E-01 | -5.49111E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.73 | mm | 0.0389 | printed | lens table of Example 2 in text.md |
| f_e1 | focal length of element 1 |  | 2.353 | mm | 0.024 | printed | table 5 |
| f_e2 | focal length of element 2 |  | -2.055 | mm | 0.021 | printed | table 5 |
| f_e3 | focal length of element 3 |  | 28.764 | mm | 0.288 | printed | table 5 |
| f_e4 | focal length of element 4 |  | 69.146 | mm | 0.691 | printed | table 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table prints -0.0095 mm in the image row: a last small shift of the image plane. It is
  included in the last distance.
- The light path is folded by a prism with one reflection and then by a second prism with two. The
  surfaces are listed as printed; after an odd number of reflections the distances are negative. The
  patent prints the indices there with a minus sign.
- The table was read by an AI from the text of the patent and traced before it was taken.
