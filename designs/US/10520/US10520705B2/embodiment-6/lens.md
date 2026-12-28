# Miniature camera lens, 6 elements, 4.76 mm, f/1.85

- lens: US10520705B2/embodiment-6
- source: US10520705B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.76
- f_number: 1.85
- half_field_deg: 39.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN Precision Co., Ltd. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces. The focal length
is 4.76 mm at f/1.85, with a half field of 39.5 degrees.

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
- Half field: 39.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.565 | air | stop |
| 2 | 1.665 | 0.823 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.611 | 0.107 | air | asphere |
| 4 | 7.704 | 0.245 | 1.671 / 19.3 | element 2, asphere |
| 5 | 3.464 | 0.317 | air | asphere |
| 6 | 8.048 | 0.322 | 1.584 / 28.2 | element 3, asphere |
| 7 | 8.51 | 0.29 | air | asphere |
| 8 | 4.942 | 0.3 | 1.614 / 26 | element 4, asphere |
| 9 | 5.099 | 0.449 | air | asphere |
| 10 | 17.387 | 0.615 | 1.544 / 56 | element 5, asphere |
| 11 | -1.746 | 0.23 | air | asphere |
| 12 | -4.297 | 0.428 | 1.534 / 55.9 | element 6, asphere |
| 13 | 1.771 | 0 | air | asphere |
| 14 | infinity | 0.5 | air |  |
| 15 | infinity | 0.11 | 1.517 / 64.2 |  |
| 16 | infinity | 0.581 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.077859 | 2.0814E-03 | -9.1913E-03 | 3.1694E-02 | -4.4165E-02 | 2.8319E-02 | -7.4865E-03 | 0 |
| 3 | 11.939 | -1.1127E-01 | 9.9045E-02 | -6.0356E-02 | 1.7046E-02 | -2.3061E-03 | -4.5917E-04 | 0 |
| 4 | 18.463 | -1.8948E-01 | 3.1406E-01 | -2.7902E-01 | 1.6793E-01 | -6.2044E-02 | 1.1639E-02 | 0 |
| 5 | 3.8762 | -1.2557E-01 | 2.5992E-01 | -1.9375E-01 | 7.2899E-02 | 2.744E-03 | 0 | 0 |
| 6 | -90.988 | -1.0213E-01 | 7.6166E-02 | -9.6712E-02 | 1.9961E-02 | 3.209E-02 | -2.433E-02 | 0 |
| 7 | 30.276 | -1.3361E-01 | 4.4085E-02 | 1.1786E-01 | -4.1392E-01 | 4.9571E-01 | -2.875E-01 | 6.6022E-02 |
| 8 | -2.3713 | -1.9413E-01 | 8.6382E-02 | 3.7774E-02 | -1.4784E-01 | 1.4279E-01 | -6.613E-02 | 1.1765E-02 |
| 9 | -8.6845 | -1.7879E-01 | 9.0716E-02 | -5.6342E-02 | 3.3122E-02 | -1.0556E-02 | 1.5827E-03 | -9.1899E-05 |
| 10 | 37.204 | 1.1364E-02 | -8.0974E-02 | 6.5965E-02 | -4.5381E-02 | 2.0965E-02 | -5.609E-03 | 8.4164E-04 |
| 11 | -5.9961 | 3.843E-02 | -7.8403E-02 | 6.7412E-02 | -3.5253E-02 | 1.2307E-02 | -2.8181E-03 | 3.9746E-04 |
| 12 | -3.4531 | -1.667E-01 | 8.1519E-02 | -1.1922E-02 | -1.266E-03 | 7.3252E-04 | -1.1887E-04 | 9.887E-06 |
| 13 | -12.25 | -1.167E-01 | 6.8884E-02 | -2.8697E-02 | 8.0923E-03 | -1.5569E-03 | 1.9811E-04 | -1.564E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 8 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | -6.5839E-05 | 2.0786E-06 |
| 11 | -3.0867E-05 | 1.0016E-06 |
| 12 | -4.2681E-07 | 7.5659E-09 |
| 13 | 6.864E-07 | -1.2739E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.76 | mm | 0.019 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.05 | mm | 0.0324 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -9.61 | mm | 0.0769 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 202.17 | mm | 1.62 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 151.44 | mm | 1.21 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.95 | mm | 0.0236 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.29 | mm | 0.0183 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
