# Miniature camera lens, 7 elements, 3.915 mm, f/2.18

- lens: US10247922B1/embodiment-2
- source: US10247922B1
- example: Embodiment 2, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.915
- f_number: 2.18
- half_field_deg: 37.4
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens from the patent "Camera optical lens". It has 7 elements and 14 aspheric
surfaces. The focal length is 3.915 mm at f/2.18, with a half field of 37.4 degrees.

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
- Half field: 37.395 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.253 | 0.22 | 1.6509 / 21.52 | 1 in the patent, element 1, asphere |
| 3 | 1.002 | 0.175 | air | 2 in the patent, asphere |
| 4 | 1.772 | 0.52 | 1.5352 / 56.09 | 3 in the patent, element 2, asphere |
| 5 | 10.976 | 0.218 | air | 4 in the patent, asphere |
| 6 | 3.848 | 0.502 | 1.5352 / 56.09 | 5 in the patent, element 3, asphere |
| 7 | 15.707 | 0.418 | air | 6 in the patent, asphere |
| 8 | -2.736 | 0.564 | 1.6397 / 23.53 | 7 in the patent, element 4, asphere |
| 9 | -12.182 | 0.099 | air | 8 in the patent, asphere |
| 10 | -3.522 | 0.442 | 1.8208 / 42.71 | 9 in the patent, element 5, asphere |
| 11 | -1.28 | 0.03 | air | 10 in the patent, asphere |
| 12 | 5.055 | 0.27 | 1.5352 / 56.09 | 11 in the patent, element 6, asphere |
| 13 | 2.884 | 0.05 | air | 12 in the patent, asphere |
| 14 | 1.887 | 0.28 | 1.9229 / 20.88 | 13 in the patent, element 7, asphere |
| 15 | 1.144 | 0.97 | air | 14 in the patent, asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.17 | 15 in the patent |
| 17 | infinity | 0.5 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -1.8538 | -4.0613E-02 | -4.5535E-02 | -1.5487E-02 | -6.3591E-02 | 6.6715E-02 | 1.3598E-02 | -3.6544E-02 |
| 3 | -1.8999 | -1.2062E-02 | -1.1078E-01 | 1.1257E-03 | -3.2804E-02 | -6.4538E-02 | 5.4792E-02 | 1.0716E-02 |
| 4 | -0.70862 | -2.2786E-02 | -8.2985E-03 | 1.2007E-01 | -4.9459E-02 | -1.1032E-01 | 1.0744E-01 | -3.0966E-03 |
| 5 | 0 | -1.2243E-01 | 9.9472E-02 | -1.1327E-02 | 1.922E-01 | -4.8713E-02 | -9.73E-02 | 1.4496E-01 |
| 6 | -6.46 | -1.1604E-01 | -4.9935E-02 | 1.0935E-01 | -3.1377E-02 | -5.9675E-03 | 1.2088E-02 | 0 |
| 7 | 0 | -5.7444E-02 | -7.9447E-02 | 3.884E-02 | -3.1356E-03 | -5.5903E-03 | -3.0523E-03 | 0 |
| 8 | 0.030025 | -3.8411E-02 | -8.6214E-03 | 2.2921E-02 | -9.8766E-03 | 6.9588E-03 | -2.1424E-03 | 0 |
| 9 | 31.258 | -7.6009E-02 | 4.4529E-02 | -1.3145E-02 | 4.5902E-03 | -5.1149E-05 | -2.0416E-03 | 1.0462E-03 |
| 10 | 0.095339 | 1.16E-02 | 2.1254E-02 | -4.0098E-03 | -2.2658E-03 | -6.5753E-04 | 1.1029E-04 | 1.8248E-04 |
| 11 | -4.7864 | -2.7731E-02 | 3.9208E-02 | -5.9559E-03 | -6.954E-04 | -1.3472E-04 | 2.0732E-05 | 1.2113E-05 |
| 12 | 0 | -2.2858E-02 | 1.0792E-03 | 3.2574E-04 | 2.0143E-05 | -9.354E-06 | -5.7868E-07 | 0 |
| 13 | -1.9406 | -1.6467E-02 | -2.6735E-03 | 5.1055E-04 | -8.4871E-05 | -4.5583E-07 | 7.1027E-07 | 1.0407E-07 |
| 14 | -4.3436 | -3.6884E-02 | 3.8358E-03 | -3.1365E-04 | 8.8252E-06 | 3.7099E-06 | 9.2086E-09 | -3.2261E-09 |
| 15 | -5.5875 | -3.3788E-02 | 3.3892E-03 | 2.3203E-05 | -1.3654E-05 | -4.3003E-07 | -2.3165E-08 | 4.2151E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.915 | mm | 0.0157 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.718 | mm | 0.0937 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 3.859 | mm | 0.0309 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.353 | mm | 0.0748 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -5.605 | mm | 0.0448 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.241 | mm | 0.0179 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -13.071 | mm | 0.105 | printed | TABLE-US-00005 or the text next to it |
| f_element7 | focal length of element 7 in air |  | -3.818 | mm | 0.0305 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
