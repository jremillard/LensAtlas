# Miniature camera lens, 4 elements, 3.651 mm, f/2.45

- lens: US8520321B2/example-4
- source: US8520321B2
- example: Working Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.651
- f_number: 2.45
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Sony Corporation from the patent "Imaging lens and imaging device". It
has 4 elements and 8 aspheric surfaces. The focal length is 3.651 mm at f/2.45.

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
- Field: image heights up to 2.921.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.88771 | 0.723 | 1.535 / 56.3 | 1 in the patent, element 1, asphere |
| 3 | -3.05145 | 0.04 | air | 2 in the patent, asphere |
| 4 | -6.58959 | 0.484 | 1.614 / 25.6 | 3 in the patent, element 2, asphere |
| 5 | 2.9837 | 0.527 | air | 4 in the patent, asphere |
| 6 | -4.71345 | 0.766 | 1.535 / 56.3 | 5 in the patent, element 3, asphere |
| 7 | -1.0542 | 0.209 | air | 6 in the patent, asphere |
| 8 | 10.33527 | 0.51 | 1.535 / 56.3 | 7 in the patent, element 4, asphere |
| 9 | 1.04347 | 0.27 | air | 8 in the patent, asphere |
| 10 | infinity | 0.1 | 1.52 / 64.2 | 9 in the patent |
| 11 | infinity | 0.874 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.1091 | 0 | -2.4998E-02 | 0 | -4.9296E-02 | 0 | 3.1757E-02 | 0 |
| 3 | 0.94185 | 0 | -2.0688E-02 | 0 | 7.213E-03 | 0 | 2.8725E-02 | 0 |
| 4 | 1.4429 | 8.902E-03 | -2.4184E-02 | 2.277E-03 | 2.1309E-02 | 4.7166E-02 | 7.1178E-02 | -5.9358E-02 |
| 5 | 0.120821 | 7.997E-03 | -1.4085E-02 | 5.5424E-02 | -2.6918E-02 | -3.4678E-02 | 4.6618E-02 | 3.5866E-02 |
| 6 | 4.13182 | -5.585E-03 | 6.0008E-02 | -6.8404E-02 | 1.3721E-02 | 8.12E-03 | -1.603E-03 | 9.5E-05 |
| 7 | -3.62423 | -3.088E-03 | -6.5285E-02 | 8.6736E-02 | -1.20759E-01 | 6.9687E-02 | -1.497E-03 | 1.2435E-02 |
| 8 | -10 | -3.0191E-02 | -1.62333E-01 | 7.2165E-02 | -1.2087E-02 | 1.6039E-02 | 4.15E-04 | -5.037E-03 |
| 9 | -6.77948 | 4.5174E-02 | -2.27122E-01 | 1.65611E-01 | -4.2182E-02 | -1.0724E-02 | 8.522E-03 | -1.649E-03 |

| surface | A10 | A12 | A16 | A18 |
|---|---|---|---|---|
| 2 | -7.0853E-02 | 1.0541E-02 | 0 | 0 |
| 3 | -6.9108E-02 | 9.137E-03 | 6.36E-03 | -9.119E-03 |
| 4 | -1.8841E-02 | 0 | 0 | 0 |
| 5 | -2.4126E-02 | 0 | 0 | 0 |
| 6 | -7.912E-03 | 0 | 0 | 0 |
| 7 | 0 | 0 | 0 | 0 |
| 8 | 0 | 0 | 0 | 0 |
| 9 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.651 | mm | 0.0146 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.289 | mm | 0.0183 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.25 | mm | 0.026 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.357 | mm | 0.0189 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, aspheric
  terms.
- **Doubtful value** `f_element2` (calculated -3.28179): table 11 f2 matches an index of 1.62 for
  lens 2, while the prescription prints 1.614, which gives -3.282.
- Field: the patent prints this height with the tables.
- Edge of the field: with the printed numbers light gets to this image height only with very large
  aberrations. No single misprint was found that explains it, so the table stays as printed.
