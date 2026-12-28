# Miniature camera lens, 5 elements, 5.88 mm, f/2.83

- lens: US9864171B2/embodiment-1
- source: US9864171B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.88
- f_number: 2.83
- half_field_deg: 21.8
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical photographing lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 5.88 mm at f/2.83, with a half field of 21.8 degrees.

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
- Half field: 21.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.406 | air | stop |
| 2 | 1.515 | 0.805 | 1.544 / 55.9 | element 1, asphere |
| 3 | 43.975 | 0.153 | air | asphere |
| 4 | 7.236 | 0.2 | 1.65 / 21.4 | element 2, asphere |
| 5 | 2.401 | 0.341 | air | asphere |
| 6 | -10.676 | 0.511 | 1.614 / 25.6 | element 3, asphere |
| 7 | -18.59 | 1.114 | air | asphere |
| 8 | -136.463 | 0.493 | 1.544 / 55.9 | element 4, asphere |
| 9 | 2.941 | 0.099 | air | asphere |
| 10 | 13.819 | 0.717 | 1.65 / 21.4 | element 5, asphere |
| 11 | -56.425 | 0.3 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.655 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.23032 | 8.3582E-03 | 4.9845E-03 | 9.3883E-03 | -5.0066E-03 | 4.0587E-03 | 0 | 0 |
| 3 | -90 | -6.9478E-02 | 2.5938E-01 | -2.6699E-01 | 9.6931E-02 | 2.3078E-02 | -2.4759E-02 | 0 |
| 4 | 34.808 | -2.7772E-01 | 9.5577E-01 | -1.3351E+00 | 9.5236E-01 | -3.8431E-01 | 4.0832E-02 | 0 |
| 5 | 0.47751 | -2.4784E-01 | 9.4759E-01 | -1.2036E+00 | 1.044E+00 | -4.623E-01 | 0 | 0 |
| 6 | 90 | -1.0322E-01 | 1.5156E-01 | 2.829E-01 | -5.9266E-01 | 6.3283E-01 | -2.823E-01 | 0 |
| 7 | -43.752 | -5.7733E-02 | 7.7139E-02 | 7.0804E-02 | -1.3323E-01 | 1.253E-01 | -4.5965E-02 | 0 |
| 8 | -90 | -1.6636E-01 | -5.2862E-02 | 6.3041E-02 | -9.0266E-03 | -5.0982E-03 | 1.5696E-03 | -5.2792E-05 |
| 9 | -7.305 | -1.3061E-01 | 4.0331E-03 | 4.2533E-02 | -3.0464E-02 | 9.984E-03 | -1.6077E-03 | 9.9073E-05 |
| 10 | 26.985 | -1.1325E-01 | 9.7554E-02 | -4.9033E-02 | 1.2453E-02 | -2.0728E-03 | 2.2281E-04 | -1.4322E-05 |
| 11 | -84 | -9.4634E-02 | 6.2161E-02 | -2.2548E-02 | 3.7579E-03 | -2.7354E-04 | -2.6102E-06 | 9.7639E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.88 | mm | 0.0235 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.86 | mm | 0.0229 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.62 | mm | 0.045 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -41.86 | mm | 0.335 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.28 | mm | 0.0422 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 17.15 | mm | 0.137 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
