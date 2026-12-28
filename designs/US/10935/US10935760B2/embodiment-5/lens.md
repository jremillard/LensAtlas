# Miniature camera lens, 7 elements, 5.46 mm, f/1.79

- lens: US10935760B2/embodiment-5
- source: US10935760B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.46
- f_number: 1.79
- half_field_deg: 36.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 7 elements and 14 aspheric surfaces. The focal length
is 5.46 mm at f/1.79, with a half field of 36.1 degrees.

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
- Half field: 36.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.64 | air | stop |
| 2 | 2.003 | 0.904 | 1.545 / 56.1 | element 1, asphere |
| 3 | -62.263 | 0.1 | air | asphere |
| 4 | -13.759 | 0.3 | 1.65 / 21.5 | element 2, asphere |
| 5 | infinity | 0.12 | air | asphere |
| 6 | -26.424 | 0.26 | 1.634 / 23.8 | element 3, asphere |
| 7 | 6.614 | 0.171 | air | asphere |
| 8 | infinity | 0.175 | air |  |
| 9 | 9.079 | 0.259 | 1.614 / 26 | element 4, asphere |
| 10 | 8.392 | 0.17 | air | asphere |
| 11 | -35.007 | 0.397 | 1.614 / 26 | element 5, asphere |
| 12 | -46.512 | 0.655 | air | asphere |
| 13 | 4.151 | 1.181 | 1.544 / 56 | element 6, asphere |
| 14 | 17.09 | 0.789 | air | asphere |
| 15 | 305.522 | 0.286 | 1.534 / 55.9 | element 7, asphere |
| 16 | 2.794 | 0.3 | air | asphere |
| 17 | infinity | 0.11 | 1.517 / 64.2 |  |
| 18 | infinity | 0.202 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.4024 | 6.6901E-03 | -1.0856E-04 | 6.943E-03 | -8.4841E-03 | 4.7086E-03 | -1.0739E-03 | 0 |
| 3 | -90 | 1.0874E-02 | 1.6989E-03 | -6.5398E-03 | 3.4987E-03 | -8.9004E-04 | 0 | 0 |
| 4 | 56.625 | 2.0164E-02 | 1.206E-02 | -2.1549E-02 | 2.0793E-02 | -8.4736E-03 | 1.5531E-03 | 0 |
| 5 | -89.673 | 2.7466E-03 | 4.9774E-03 | 2.9501E-03 | 1.6414E-03 | 0 | 0 | 0 |
| 6 | 86.446 | -2.6789E-03 | 3.6449E-03 | 2.0751E-03 | -1.7236E-03 | 0 | 0 | 0 |
| 7 | -81.532 | 5.036E-02 | -4.1633E-02 | 5.5872E-02 | -5.5901E-02 | 2.9556E-02 | -7.5092E-03 | 0 |
| 9 | 48.247 | -9.4499E-02 | 9.4039E-02 | -2.3146E-01 | 2.3066E-01 | -1.3042E-01 | 2.9483E-02 | 0 |
| 10 | 32.666 | -1.3917E-01 | 1.6259E-01 | -2.3605E-01 | 1.726E-01 | -7.4892E-02 | 1.5552E-02 | 0 |
| 11 | -90 | -1.6257E-01 | 1.7379E-01 | -1.1078E-01 | 3.0315E-02 | 1.9665E-03 | -1.9845E-03 | 0 |
| 12 | -90 | -1.2681E-01 | 1.0917E-01 | -6.6229E-02 | 3.4898E-02 | -1.292E-02 | 2.6314E-03 | -2.2395E-04 |
| 13 | -0.77591 | -5.4432E-02 | 2.3385E-02 | -1.2143E-02 | 5.2551E-03 | -1.6662E-03 | 3.4613E-04 | -4.3747E-05 |
| 14 | -35.813 | -1.4367E-02 | 2.0621E-03 | -5.3644E-04 | 3.4332E-04 | -1.3056E-04 | 2.6793E-05 | -3.2208E-06 |
| 15 | 90 | -1.6031E-01 | 7.8135E-02 | -2.5667E-02 | 6.1994E-03 | -1.0266E-03 | 1.0959E-04 | -7.14E-06 |
| 16 | -16.265 | -7.6535E-02 | 3.0466E-02 | -8.633E-03 | 1.7305E-03 | -2.5029E-04 | 2.566E-05 | -1.7347E-06 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | 0 | 0 |
| 4 | 0 | 0 |
| 5 | 0 | 0 |
| 6 | 0 | 0 |
| 7 | 0 | 0 |
| 9 | 0 | 0 |
| 10 | 0 | 0 |
| 11 | 0 | 0 |
| 12 | 0 | 0 |
| 13 | 3.0339E-06 | -8.8117E-08 |
| 14 | 2.119E-07 | -5.7796E-09 |
| 15 | 2.5772E-07 | -3.9519E-09 |
| 16 | 6.7763E-08 | -1.1403E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.46 | mm | 0.0218 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.58 | mm | 0.0286 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.16 | mm | 0.169 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -8.32 | mm | 0.0666 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -210.95 | mm | 1.69 | printed | TABLE-US-00012 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -233.66 | mm | 1.87 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 9.76 | mm | 0.0781 | printed | TABLE-US-00012 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -5.28 | mm | 0.0422 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
