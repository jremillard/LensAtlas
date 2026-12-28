# Camera lens, 5 elements, 10.24 mm, f/3

- lens: US10802251B2/embodiment-1
- source: US10802251B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 10.24
- f_number: 3
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly,
image capturing apparatus and electronic device". It has 5 elements and 10 aspheric surfaces. The
focal length is 10.24 mm at f/3, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.418 | air | stop |
| 2 | 2.942 | 1.062 | 1.545 / 56 | element 1, asphere |
| 3 | -7.202 | 0.171 | air | asphere |
| 4 | -3.151 | 1.351 | 1.614 / 26 | element 2, asphere |
| 5 | 10.908 | 0.05 | air | asphere |
| 6 | 2.874 | 1.22 | 1.671 / 19.5 | element 3, asphere |
| 7 | 2.949 | 0.38 | air | asphere |
| 8 | 12.992 | 0.382 | 1.66 / 20.4 | element 4, asphere |
| 9 | -15.23 | 0.495 | air | asphere |
| 10 | -5.055 | 0.372 | 1.634 / 23.8 | element 5, asphere |
| 11 | -17.742 | 1.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 2.814 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.19357 | -3.0737E-03 | -1.4078E-03 | 8.2386E-04 | -5.8941E-04 | 1.503E-04 | -2.1177E-05 | 0 |
| 3 | 0.43089 | 1.8183E-02 | -8.2376E-03 | 2.5022E-03 | -1.4182E-03 | 5.2619E-04 | -7.342E-05 | 0 |
| 4 | -2.3443 | 5.6126E-02 | -2.578E-02 | 8.4219E-03 | -2.2988E-03 | 5.6562E-04 | -6.8904E-05 | 0 |
| 5 | 25.78 | 5.8511E-02 | -5.7532E-02 | 2.63E-02 | -4.9505E-03 | -5.3277E-04 | 2.2291E-04 | 0 |
| 6 | -0.35662 | -4.5426E-03 | -1.2839E-02 | -1.6965E-03 | 7.5824E-03 | -3.5507E-03 | 5.2388E-04 | 0 |
| 7 | 1.2147 | -9.3182E-02 | 9.8079E-02 | -7.0749E-02 | 1.3129E-02 | 6.7491E-03 | -2.1697E-03 | 0 |
| 8 | -3.5593 | -8.0541E-02 | -1.4709E-02 | 3.5955E-01 | -5.7337E-01 | 3.8815E-01 | -1.2253E-01 | 1.4786E-02 |
| 9 | 49.137 | -4.5564E-02 | -5.5895E-02 | 4.196E-01 | -6.1046E-01 | 3.998E-01 | -1.2441E-01 | 1.4922E-02 |
| 10 | -27.612 | -9.0423E-02 | -9.0067E-02 | 3.4843E-01 | -4.402E-01 | 2.7153E-01 | -8.2276E-02 | 9.7895E-03 |
| 11 | 48.206 | -6.3676E-02 | 2.2143E-02 | 1.8183E-02 | -3.6778E-02 | 2.299E-02 | -6.4695E-03 | 6.9134E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 10.24 | mm | 0.041 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.98 | mm | 0.0318 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.84 | mm | 0.0307 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 22.36 | mm | 0.179 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.68 | mm | 0.0854 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -11.28 | mm | 0.0902 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
