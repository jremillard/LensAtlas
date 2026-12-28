# Wide-angle lens, 6 elements, 3.04 mm, f/2.25

- lens: US10656386B2/embodiment-7
- source: US10656386B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.04
- f_number: 2.25
- half_field_deg: 46.1
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The
focal length is 3.04 mm at f/2.25, with a half field of 46.1 degrees.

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
- Half field: 46.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.061 | air | stop |
| 2 | 2.278 | 0.344 | 1.545 / 56.1 | element 1, asphere |
| 3 | 5.245 | 0.1 | air | asphere |
| 4 | 101.904 | 0.544 | 1.545 / 56.1 | element 2, asphere |
| 5 | -2.115 | 0.03 | air | asphere |
| 6 | 3.211 | 0.24 | 1.614 / 25.6 | element 3, asphere |
| 7 | 1.756 | 0.364 | air | asphere |
| 8 | -1.639 | 0.28 | 1.584 / 28.2 | element 4, asphere |
| 9 | 22.828 | 0.052 | air | asphere |
| 10 | 2.37 | 0.927 | 1.545 / 56.1 | element 5, asphere |
| 11 | -0.605 | 0.034 | air | asphere |
| 12 | 13.828 | 0.356 | 1.545 / 56.1 | element 6, asphere |
| 13 | 0.574 | 0.8 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.328 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 7.2241 | -1.1706E-01 | -3.6991E-01 | 3.3429E-01 | -5.2375E-01 | -6.1512E-01 | 1.9983E-01 | 0 |
| 3 | 20.999 | -2.4989E-02 | -3.9752E-01 | -5.4505E-01 | 3.841E-01 | 6.3356E-01 | -2.3966E-01 | 0 |
| 4 | 90 | 1.4018E-01 | -3.9273E-01 | 4.6233E-01 | -3.0545E+00 | 4.5854E+00 | -7.9922E-02 | -1.9321E+00 |
| 5 | -1.2504 | 6.4091E-02 | -2.9874E-01 | -7.5879E-02 | 9.416E-01 | -2.2802E+00 | 2.4238E+00 | -9.3649E-01 |
| 6 | -90 | 8.8693E-02 | -1.4561E+00 | 3.0922E+00 | -4.8163E+00 | 4.0679E+00 | -1.5636E+00 | 2.3882E-01 |
| 7 | -9.4138 | 4.6931E-02 | -4.8437E-01 | 9.2595E-01 | -1.05E+00 | 7.3587E-01 | -2.9834E-01 | 5.2793E-02 |
| 8 | -9.7767 | 8.3471E-02 | -5.6388E-01 | 1.1589E+00 | -9.2372E-01 | 2.1883E-01 | 8.1311E-02 | -3.7093E-02 |
| 9 | 83.862 | -2.9456E-01 | 7.1601E-01 | -1.548E+00 | 1.8914E+00 | -1.3608E+00 | 5.4084E-01 | -8.8844E-02 |
| 10 | -89.995 | -1.1263E-01 | 3.0204E-01 | -3.9259E-01 | 2.9758E-01 | -1.3386E-01 | 3.2821E-02 | -3.4169E-03 |
| 11 | -3.8521 | -1.1134E-01 | 4.1855E-02 | 1.1898E-01 | -1.0257E-01 | 3.481E-02 | -5.588E-03 | 3.5139E-04 |
| 12 | -6.8727 | -4.7838E-02 | -3.2319E-02 | 1.3238E-02 | -1.5986E-04 | -2.866E-04 | -5.4332E-07 | 3.462E-06 |
| 13 | -5.2264 | -5.367E-02 | 5.2634E-03 | 2.6646E-03 | -1.4834E-03 | 3.2522E-04 | -3.5011E-05 | 1.4946E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.04 | mm | 0.0122 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.1 | mm | 0.0568 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.81 | mm | 0.0305 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.73 | mm | 0.0538 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.61 | mm | 0.0209 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 0.99 | mm | 0.00792 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -1.11 | mm | 0.00888 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
