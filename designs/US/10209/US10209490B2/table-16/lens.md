# Miniature camera lens, 6 elements, 5.23 mm, f/3.2

- lens: US10209490B2/table-16
- source: US10209490B2
- example: Table 16, TABLE-US-00016 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.23
- f_number: 3.2
- half_field_deg: 33.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical imaging system for
pickup". It has 6 elements and 12 aspheric surfaces. The focal length is 5.23 mm at f/3.2, with a
half field of 33.3 degrees.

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
- Half field: 33.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.133 | air | stop |
| 2 | 2.127 | 0.74 | 1.543 / 56.5 | element 1, asphere |
| 3 | -4.513 | 0.05 | air | asphere |
| 4 | -33.1 | 0.337 | 1.607 / 26.6 | element 2, asphere |
| 5 | 3.003 | 0.669 | air | asphere |
| 6 | -2.741 | 0.55 | 1.583 / 30.2 | element 3, asphere |
| 7 | -1.895 | 0.177 | air | asphere |
| 8 | -1.947 | 0.644 | 1.543 / 56.5 | element 4, asphere |
| 9 | -1.338 | 0.088 | air | asphere |
| 10 | 2.412 | 0.348 | 1.633 / 23.4 | element 5, asphere |
| 11 | 1.245 | 0.717 | air | asphere |
| 12 | -21.655 | 0.842 | 1.633 / 23.4 | element 6, asphere |
| 13 | 4.869 | 0.5 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.223 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.52002 | -2.2882E-03 | -2.0336E-02 | 1.7468E-02 | -3.7433E-02 | 0 | 0 | 0 |
| 3 | -41.757 | -4.3478E-02 | -3.3478E-02 | 1.0946E-02 | -2.1546E-02 | -2.3437E-03 | 0 | 0 |
| 4 | 9.6483 | 4.1633E-03 | -2.9133E-02 | 1.4544E-02 | -1.4235E-03 | -9.5429E-04 | 0 | 0 |
| 5 | -12.96 | 5.1902E-02 | 3.9326E-04 | 3.3018E-03 | 6.1496E-03 | -1.5001E-03 | 0 | 0 |
| 6 | -4.3835 | -6.7165E-02 | -8.4176E-03 | 1.1048E-03 | 7.3904E-04 | 2.6753E-04 | 0 | 0 |
| 7 | 0.8873 | -5.3495E-03 | 3.5726E-04 | 2.1546E-03 | 1.498E-03 | 0 | 0 | 0 |
| 8 | 0.82627 | -7.7651E-04 | 1.3896E-03 | 1.0569E-03 | 9.9043E-04 | 0 | 0 | 0 |
| 9 | -2.409 | -2.4408E-02 | -1.9213E-03 | -1.6501E-04 | 4.4558E-04 | 4.1869E-05 | 0 | 0 |
| 10 | -12.287 | -5.2986E-02 | 3.049E-03 | 2.8577E-04 | -6.2786E-05 | 1.5022E-05 | -1.1361E-08 | -1.0225E-08 |
| 11 | -4.0951 | -3.639E-02 | 6.1154E-03 | -5.2203E-04 | 1.1444E-05 | 1.3273E-06 | 3.1565E-09 | -5.2233E-10 |
| 12 | -1 | 5.4006E-03 | 1.8569E-04 | -5.4768E-05 | 2.4222E-07 | 2.7118E-09 | -2.643E-09 | 2.8453E-11 |
| 13 | -75.574 | -2.4892E-02 | 2.8463E-03 | -1.9231E-05 | -1.2751E-05 | 1.454E-07 | 8.2132E-09 | 6.0409E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.23 | mm | 0.0209 | printed | TABLE-US-00016 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.77 | mm | 0.0222 | printed | TABLE-US-00016 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.52 | mm | 0.0362 | printed | TABLE-US-00016 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 8.49 | mm | 0.0679 | printed | TABLE-US-00016 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 5.74 | mm | 0.0459 | printed | TABLE-US-00016 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -4.59 | mm | 0.0367 | printed | TABLE-US-00016 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -6.21 | mm | 0.0497 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
