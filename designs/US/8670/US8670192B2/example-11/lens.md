# Camera lens, 5 elements, 4.45 mm

- lens: US8670192B2/example-11
- source: US8670192B2
- example: Example 11, TABLE-US-00011 in text.md
- type: camera lens
- elements: 5
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.45
- f_number: 1.8
- half_field_deg: 29.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Fujifilm Corporation from the patent "Imaging lens and imaging apparatus". It has 5
elements and 6 aspheric surfaces. The focal length is 4.45 mm.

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
- Half field: 29.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.6876 | 1.196 | 1.58913 / 61.1 | element 1 |
| 2 | 3.2342 | 1.9998 | air |  |
| 3 | 7.0374 | 3.4858 | 1.804 / 46.6 | element 2 |
| 4 | -6.624 | 0.7344 | air |  |
| 5 | infinity | 1.5965 | air | stop |
| 6 | -3.044 | 0.7 | 1.61396 / 25.5 | element 3, asphere |
| 7 | 6.5061 | 0.15 | air | asphere |
| 8 | 4.7528 | 1.7667 | 1.53389 / 56 | element 4, asphere |
| 9 | -5.2625 | 0.2 | air | asphere |
| 10 | 5.9372 | 1.6 | 1.53389 / 56 | element 5, asphere |
| 11 | -15.9569 | 4 | air | asphere |
| 12 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 13 | infinity | 0.9678 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | -1 | 2.2820765E-03 | -1.2352655E-03 | -5.5678464E-04 | -2.8296771E-05 | 6.6937122E-05 | 3.3885141E-05 | -3.8453317E-05 |
| 7 | -1 | -1.8803077E-03 | -1.6400649E-03 | -3.0771395E-04 | 7.3037624E-05 | 1.7425138E-05 | -2.2032529E-04 | 7.7273291E-05 |
| 8 | -4.1504 | -1.1280643E-03 | 3.4334312E-03 | 4.9428824E-05 | -3.898649E-05 | -1.8869013E-05 | -2.3535064E-06 | -1.5371632E-05 |
| 9 | -6.247 | -3.2533317E-03 | -3.1756872E-04 | 5.3206875E-05 | 2.9519968E-04 | 6.9578277E-05 | 4.3240961E-05 | 0 |
| 10 | -1 | -2.5254415E-03 | -1.7810999E-04 | 1.3346522E-05 | 1.0968766E-05 | 3.7021783E-05 | 3.8744691E-05 | 0 |
| 11 | -1 | 1.3112888E-03 | 1.221996E-04 | -1.0953295E-04 | -9.6297224E-05 | 1.3114347E-05 | 6.96928E-05 | 0 |

| surface | A10 |
|---|---|
| 6 | -1.0429531E-05 |
| 7 | -1.4400348E-05 |
| 8 | 6.0821184E-06 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.45 | mm | 0.0178 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
- Field: the plots of the patent are labelled up to this angle.
- Aperture: the plots of the patent are labelled with this F-number.
