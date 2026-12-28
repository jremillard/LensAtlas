# Miniature camera lens, 7 elements, 3.685 mm, f/1.81

- lens: US10330895B2/embodiment-2
- source: US10330895B2
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.685
- f_number: 1.81
- half_field_deg: 37.97
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC TECHNOLOGIES PTE. LTD. from the patent "Camera optical lens". It has
7 elements and 13 aspheric surfaces. The focal length is 3.685 mm at f/1.81, with a half field of
37.97 degrees.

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
- Half field: 37.97 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.3 | air | stop in the patent, stop |
| 2 | 1.787 | 0.499 | 1.544 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 4.52 | 0.03 | air | 2 in the patent, asphere |
| 4 | 1.639 | 0.272 | 1.66 / 20.41 | 3 in the patent, element 2, asphere |
| 5 | 1.372 | 0.443 | air | 4 in the patent, asphere |
| 6 | 18.218 | 0.563 | 1.544 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -8.447 | 0.082 | air | 6 in the patent, asphere |
| 8 | 7.53 | 0.23 | 1.91 / 23 | 7 in the patent, element 4, asphere |
| 9 | 4.703 | 0.076 | air | 8 in the patent, asphere |
| 10 | 19.89 | 0.2 | 1.85 / 21.4 | 9 in the patent, element 5, asphere |
| 11 | -601.005 | 0.242 | air | 10 in the patent |
| 12 | 2.805 | 0.427 | 1.544 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -8.961 | 0.557 | air | 12 in the patent, asphere |
| 14 | -5.80972 | 0.26 | 1.535 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | 1.817819 | 0.175 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.516 / 64.16 | 15 in the patent |
| 17 | infinity | 0.393 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.81608 | 2.1737E-02 | -2.184E-02 | 3.742E-02 | -4.1953E-02 | 1.3434E-02 | 1.1882E-02 | -9.8503E-03 |
| 3 | -8.2914 | -6.2634E-01 | 2.2574E+00 | -5.137E+00 | 7.505E+00 | -6.7691E+00 | 3.413E+00 | -7.3708E-01 |
| 4 | -2.453 | -6.143E-01 | 1.9911E+00 | -4.2986E+00 | 6.2146E+00 | -5.6373E+00 | 2.8826E+00 | -6.3495E-01 |
| 5 | -0.10787 | -1.795E-01 | 2.4516E-01 | -3.6519E-01 | 6.5972E-01 | -8.8129E-01 | 6.5573E-01 | -2.0084E-01 |
| 6 | 39.197 | -5.5312E-02 | 1.4402E-01 | -8.8512E-01 | 2.1415E+00 | -2.9546E+00 | 2.126E+00 | -6.3329E-01 |
| 7 | 53.364 | -3.0377E-01 | 7.3757E-01 | -1.6098E+00 | 2.0332E+00 | -1.5779E+00 | 7.0985E-01 | -1.4494E-01 |
| 8 | 15.458 | -4.2167E-01 | 8.2304E-01 | -1.1946E+00 | 1.0886E+00 | -5.7553E-01 | 1.6615E-01 | -2.0584E-02 |
| 9 | -53.588 | -2.2286E-01 | 3.9554E-01 | -7.6202E-01 | 8.8825E-01 | -5.8369E-01 | 2.0389E-01 | -2.9069E-02 |
| 10 | 32.997 | 4.7196E-02 | 2.2134E-02 | -3.8098E-01 | 5.6059E-01 | -3.7875E-01 | 1.2456E-01 | -1.5902E-02 |
| 12 | -0.47933 | -2.0231E-03 | -2.077E-01 | 1.5623E-01 | -1.3353E-02 | -3.5368E-02 | 1.531E-02 | -1.9555E-03 |
| 13 | 10.659 | 2.0528E-01 | -3.3494E-01 | 1.8659E-01 | -1.8783E-02 | -2.3086E-02 | 9.0763E-03 | -1.0065E-03 |
| 14 | 5.4508 | -2.0301E-01 | -2.0478E-02 | 6.518E-02 | -2.1155E-02 | 2.6141E-03 | -9.4894E-05 | -2.4885E-06 |
| 15 | -6.4639 | -1.863E-01 | 8.6098E-02 | -2.6116E-02 | 5.1353E-03 | -6.2899E-04 | 4.0585E-05 | -1.0307E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.685 | mm | 0.0147 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.087 | mm | 0.0407 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -21.22 | mm | 0.17 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.655 | mm | 0.0852 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -14.25 | mm | 0.114 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 22.573 | mm | 0.181 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 3.966 | mm | 0.0317 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -2.548 | mm | 0.0204 | printed | TABLE-US-00005 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.97 deg | 2.934 | mm | 0.0587 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height, conic constants.
- **Doubtful value** `f_element2` (calculated -21.448): R3, R4, d3 and n2 give -21.45 against
  printed -21.22.
