# Miniature camera lens, 6 elements, 3.66 mm, f/2.41

- lens: US12392997B2/embodiment-3
- source: US12392997B2
- example: Embodiment 3, TABLE-US-00005 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.66
- f_number: 2.41
- half_field_deg: 41.21
- wavelength_um: 0.555
- reading: program

## Description

A miniature camera lens by JIANGXI JINGCHAO OPTICAL CO., LTD. from the patent "Optical system, image
capturing module, and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 3.66 mm at f/2.41, with a half field of 41.21 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 555 nm (green), see the notes. The Abbe number is as printed.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.21 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.153 | air | stop in the patent, stop |
| 2 | 1.592 | 0.673 | 1.546 / 56.14 | 1 in the patent, element 1, asphere |
| 3 | 10.272 | 0.052 | air | 2 in the patent, asphere |
| 4 | 10.888 | 0.294 | 1.546 / 56.14 | 3 in the patent, element 2, asphere |
| 5 | 9.693 | 0.105 | air | 4 in the patent, asphere |
| 6 | -11.954 | 0.262 | 1.666 / 20.37 | 5 in the patent, element 3, asphere |
| 7 | -38.826 | 0.235 | air | 6 in the patent, asphere |
| 8 | -71.823 | 0.335 | 1.645 / 23.54 | 7 in the patent, element 4, asphere |
| 9 | 4.854 | 0.212 | air | 8 in the patent, asphere |
| 10 | 2.924 | 0.714 | 1.546 / 56.14 | 9 in the patent, element 5, asphere |
| 11 | -2.922 | 0.322 | air | 10 in the patent, asphere |
| 12 | 112.513 | 0.332 | 1.546 / 56.14 | 11 in the patent, element 6, asphere |
| 13 | 1.307 | 0.301 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.518 / 64.17 | 13 in the patent |
| 15 | infinity | 0.399 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.4978 | 1.2371E-01 | -3.2929E-02 | -1.6451E-01 | 6.4984E-01 | -1.3752E+00 | 1.5923E+00 | -7.864E-01 |
| 3 | -34.503 | 3.9205E-02 | -5.076E-01 | 3.2833E+00 | -1.2062E+01 | 2.6615E+01 | -3.7705E+01 | 3.5321E+01 |
| 4 | -17.992 | 3.7243E-02 | -3.4734E-01 | 6.6264E-01 | 6.7989E+00 | -4.7885E+01 | 1.3409E+02 | -1.9561E+02 |
| 5 | -50 | -1.0998E-01 | -1.6074E-01 | -2.0223E+00 | 1.4063E+01 | -4.5003E+01 | 7.9591E+01 | -7.2771E+01 |
| 6 | 24.038 | -3.2525E-02 | -4.4954E-01 | -1.7538E-01 | 5.6424E+00 | -1.9002E+01 | 3.4661E+01 | -3.2986E+01 |
| 7 | 30 | 1.1624E-01 | -3.1284E-01 | 7.1762E-01 | -6.1903E-01 | 3.082E-01 | -8.0246E-02 | 0 |
| 8 | 50 | -1.1661E-01 | 3.565E-01 | -1.7225E+00 | 6.6102E+00 | -1.6691E+01 | 2.6529E+01 | -2.5781E+01 |
| 9 | -32.271 | -2.1245E-01 | 1.3812E-01 | 1.4935E-01 | -5.9366E-01 | 9.1414E-01 | -8.3435E-01 | 4.5479E-01 |
| 10 | -10.343 | -8.168E-03 | -2.174E-01 | 4.9639E-01 | -6.9442E-01 | 6.177E-01 | -3.5274E-01 | 1.2244E-01 |
| 11 | -37.734 | 2.1417E-02 | -6.126E-02 | 6.1822E-02 | -1.6543E-02 | -1.182E-02 | 1.0028E-02 | -3.055E-03 |
| 12 | -40 | -3.5847E-01 | 1.8475E-01 | -2.1902E-02 | -8.2219E-03 | 2.553E-03 | -3.5306E-05 | -7.456E-05 |
| 13 | -7.2234 | -2.0972E-01 | 1.5782E-01 | -8.9237E-02 | 3.7445E-02 | -1.1354E-02 | 2.3301E-03 | -3.0019E-04 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 0 | 0 |
| 3 | -2.0334E+01 | 5.3735E+00 |
| 4 | 1.4749E+02 | -4.5559E+01 |
| 5 | 2.6641E+01 | 0 |
| 6 | 1.2447E+01 | 0 |
| 7 | 0 | 0 |
| 8 | 1.399E+01 | -3.2543E+00 |
| 9 | -1.3556E-01 | 1.6935E-02 |
| 10 | -2.3083E-02 | 1.7951E-03 |
| 11 | 4.3515E-04 | -2.4154E-05 |
| 12 | 1.1111E-05 | -5.1714E-07 |
| 13 | 2.1739E-05 | -6.7383E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.66 | mm | 0.0146 | printed | TABLE-US-00005 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.36 | mm | 0.0269 | printed | TABLE-US-00005 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -177.22 | mm | 1.42 | printed | TABLE-US-00005 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -26.01 | mm | 0.208 | printed | TABLE-US-00005 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -7.05 | mm | 0.0564 | printed | TABLE-US-00005 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00005 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.43 | mm | 0.0194 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: object distance.
- Index: The text says that focal length, refractive index and Abbe number are values at 555 nm.
