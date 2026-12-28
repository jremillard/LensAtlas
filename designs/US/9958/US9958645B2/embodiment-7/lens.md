# Miniature camera lens, 6 elements, 3.89 mm, f/2.1

- lens: US9958645B2/embodiment-7
- source: US9958645B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 2.1
- half_field_deg: 39
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and electronic device". It has 6 elements and 12 aspheric surfaces.
The focal length is 3.89 mm at f/2.1, with a half field of 39 degrees.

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
- Half field: 39.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.287 | air | stop |
| 2 | 1.519 | 0.577 | 1.544 / 56 | element 1, asphere |
| 3 | 18.369 | 0.067 | air | asphere |
| 4 | infinity | 0.23 | 1.66 / 20.4 | element 2, asphere |
| 5 | 4.615 | 0.35 | air | asphere |
| 6 | 8.218 | 0.286 | 1.544 / 56 | element 3, asphere |
| 7 | 15.013 | 0.297 | air | asphere |
| 8 | -2.378 | 0.3 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.041 | 0.132 | air | asphere |
| 10 | 2.641 | 0.51 | 1.544 / 56 | element 5, asphere |
| 11 | 2.379 | 0.268 | air | asphere |
| 12 | 1.313 | 0.52 | 1.544 / 56 | element 6, asphere |
| 13 | 1.198 | 0.5 | air | asphere |
| 14 | infinity | 0.145 | 1.517 / 64.2 |  |
| 15 | infinity | 0.453 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.45242 | 4.3368E-03 | 2.3676E-02 | -4.1573E-02 | -1.2364E-02 | 7.1334E-02 | -8.702E-02 | 7.2094E-03 |
| 3 | 90 | -9.2227E-02 | 2.5667E-01 | -5.8184E-01 | 6.9119E-01 | -5.8133E-01 | 2.2742E-01 | -3.0995E-03 |
| 4 | 0 | -7.5624E-02 | 3.2462E-01 | -4.3371E-01 | 1.6731E-01 | 8.8371E-02 | -3.1152E-02 | 1.2539E-03 |
| 5 | 4.0173 | -2.5366E-02 | 1.5813E-01 | -1.4869E-01 | -1.5237E-02 | 1.7848E-01 | -6.771E-02 | -1.6999E-03 |
| 6 | -73.598 | -1.8899E-01 | 3.7414E-01 | -1.9629E+00 | 4.9916E+00 | -7.424E+00 | 6.0133E+00 | -1.9476E+00 |
| 7 | 41.074 | -2.1427E-01 | 5.8502E-01 | -1.9856E+00 | 3.5446E+00 | -3.7976E+00 | 2.3187E+00 | -5.7637E-01 |
| 8 | -7.8475 | -1.3188E-01 | 3.9837E-01 | -6.1468E-01 | 3.5177E-01 | -5.6586E-03 | -3.9122E-02 | -2.6498E-03 |
| 9 | -14.975 | -1.1688E-01 | 1.4106E-01 | -1.3684E-01 | 8.8338E-02 | -1.3934E-02 | -1.0179E-02 | 3.2433E-03 |
| 10 | -0.57154 | 8.0268E-03 | -1.3906E-01 | 1.0429E-01 | -5.1139E-02 | 1.5352E-02 | -2.3573E-03 | 1.4007E-04 |
| 11 | -31.118 | 1.0656E-01 | -1.2339E-01 | 6.1796E-02 | -2.0404E-02 | 4.22E-03 | -5.0451E-04 | 2.6888E-05 |
| 12 | -5.4354 | -2.3222E-01 | 1.1181E-01 | -3.7307E-02 | 8.3744E-03 | -1.1709E-03 | 9.7018E-05 | -3.8352E-06 |
| 13 | -0.95419 | -3.6711E-01 | 2.0661E-01 | -9.2037E-02 | 2.5911E-02 | -4.2499E-03 | 3.708E-04 | -1.3265E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.0156 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.01 | mm | 0.0241 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.99 | mm | 0.0559 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 32.89 | mm | 0.263 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -20.73 | mm | 0.166 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -140.89 | mm | 1.13 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 42.36 | mm | 0.339 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
