# Miniature camera lens, 6 elements, 4.24 mm, f/2.49

- lens: US11841550B2/embodiment-2
- source: US11841550B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.24
- f_number: 2.49
- half_field_deg: 30
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 4.24 mm at f/2.49, with a half field of 30 degrees.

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
- Half field: 30.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.158 | air | stop |
| 2 | -2.258 | 0.362 | 1.669 / 19.5 | element 1, asphere |
| 3 | -2.646 | 0.05 | air | asphere |
| 4 | -12.373 | 0.777 | 1.544 / 56 | element 2, asphere |
| 5 | -2.176 | 0.07 | air | asphere |
| 6 | infinity | 3 | 1.517 / 64.2 |  |
| 7 | infinity | 0.06 | air |  |
| 8 | -11.403 | 0.244 | 1.679 / 18.4 | element 3, asphere |
| 9 | 5.773 | 0.264 | air | asphere |
| 10 | 100 | 0.9 | 1.544 / 56 | element 4, asphere |
| 11 | -2.831 | 0.1 | air | asphere |
| 12 | infinity | 0 | air |  |
| 13 | 4.932 | 0.717 | 1.529 / 45.4 | element 5, asphere |
| 14 | 15.476 | 0.226 | air | asphere |
| 15 | 1.388 | 0.427 | 1.544 / 56 | element 6, asphere |
| 16 | 0.94 | 0.77 | air | asphere |
| 17 | infinity | 0.21 | 1.517 / 64.2 |  |
| 18 | infinity | 0.172 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -2.9528 | 5.2869E-02 | -2.999E-01 | 9.736E-01 | -1.6956E+00 | 1.5204E+00 | -5.4153E-01 | 0 |
| 3 | -2.7735 | 4.3199E-02 | -1.4586E-01 | 2.4919E-01 | -1.4412E-01 | -2.7818E-02 | 5.3747E-02 | 0 |
| 4 | -15.219 | -1.5678E-02 | -2.0138E-01 | 3.4801E-01 | -2.9834E-01 | 8.6987E-02 | 1.1345E-02 | 0 |
| 5 | 1.5716 | -9.0889E-03 | 9.3024E-03 | -2.0912E-02 | 2.4729E-02 | -1.4313E-02 | 3.4058E-03 | 0 |
| 8 | -50 | 1.2411E-02 | 3.0994E-03 | -4.86E-06 | -1.1679E-04 | -1.5201E-05 | 4.0862E-06 | 0 |
| 9 | 1.3725 | 1.8229E-03 | 2.6786E-03 | 4.0338E-04 | 1.1609E-05 | -2.0121E-05 | -6.3483E-06 | 0 |
| 10 | -1 | 2.3761E-02 | -2.2344E-02 | 1.4925E-02 | -4.8454E-03 | 9.385E-04 | -8.3296E-05 | 0 |
| 11 | -1.5043 | 3.2358E-02 | -3.0663E-02 | 2.0591E-02 | -7.8009E-03 | 1.6023E-03 | -1.2635E-04 | 0 |
| 13 | 1.9893 | 1.7215E-02 | -1.747E-02 | 1.5491E-02 | -6.6235E-03 | 1.2516E-03 | -8.686E-05 | 0 |
| 14 | 43.122 | 8.9721E-03 | -1.1945E-02 | 1.3762E-02 | -6.5331E-03 | 1.234E-03 | -8.0429E-05 | 0 |
| 15 | -3.9592 | 3.2468E-02 | -9.3888E-02 | 4.0096E-02 | -6.198E-03 | -3.9686E-04 | 2.2195E-04 | -1.7361E-05 |
| 16 | -2.5703 | 7.1476E-02 | -1.427E-01 | 8.8349E-02 | -3.0639E-02 | 6.3595E-03 | -7.3727E-04 | 3.6451E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.24 | mm | 0.017 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -36.73 | mm | 0.294 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 4.73 | mm | 0.0378 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -5.61 | mm | 0.0449 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.08 | mm | 0.0406 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 13.36 | mm | 0.107 | printed | TABLE-US-00003 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.05 | mm | 0.0644 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
