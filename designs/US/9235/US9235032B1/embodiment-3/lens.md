# Miniature camera lens, 6 elements, 4.11 mm, f/2.23

- lens: US9235032B1/embodiment-3
- source: US9235032B1
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 2.23
- half_field_deg: 36
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens,
image capturing device and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.11 mm at f/2.23, with a half field of 36 degrees.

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
- Half field: 36.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.24 | air | stop |
| 2 | 1.777 | 0.632 | 1.544 / 55.9 | element 1, asphere |
| 3 | 95.236 | 0.086 | air | asphere |
| 4 | 17.416 | 0.26 | 1.64 / 23.3 | element 2, asphere |
| 5 | 2.979 | 0.362 | air | asphere |
| 6 | 32.941 | 0.6 | 1.53 / 55.8 | element 3, asphere |
| 7 | -6.525 | 0.445 | air | asphere |
| 8 | -2.488 | 0.461 | 1.53 / 55.8 | element 4, asphere |
| 9 | -1.229 | 0.05 | air | asphere |
| 10 | 10.424 | 0.26 | 1.64 / 23.3 | element 5, asphere |
| 11 | 4.517 | 0.456 | air | asphere |
| 12 | -66.667 | 0.586 | 1.53 / 55.8 | element 6, asphere |
| 13 | 1.861 | 0.451 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.153 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -3.5794 | 8.3114E-02 | -2.5602E-02 | 1.7479E-02 | -1.0121E-02 | 6.2431E-03 | -9.9095E-03 | 0 |
| 3 | 3 | -4.7558E-02 | 1.1163E-01 | -1.3351E-01 | 3.1473E-02 | -4.0495E-04 | 0 | 0 |
| 4 | -10 | -8.5598E-02 | 2.7002E-01 | -5.1549E-01 | 7.3817E-01 | -8.0575E-01 | 4.9981E-01 | -1.2E-01 |
| 5 | -15 | 2.0672E-02 | 1.3722E-01 | -1.9397E-01 | 1.2654E-01 | 2.0423E-02 | -8.1745E-02 | 4.12E-02 |
| 6 | -10 | -9.0666E-02 | -9.9574E-03 | -3.6866E-02 | 2.3662E-02 | -3.6394E-02 | 7.7076E-03 | 0 |
| 7 | -5.7208 | -8.4972E-02 | -1.2064E-02 | -1.3486E-02 | 1.2708E-03 | -1.7567E-04 | 0 | 0 |
| 8 | 1.5652 | -3.1942E-02 | 7.6629E-03 | 3.0254E-02 | -6.4867E-03 | -4.6604E-04 | -2.2411E-05 | 0 |
| 9 | -0.68371 | 9.6966E-02 | -8.6073E-02 | 8.7104E-02 | -2.7431E-02 | 2.442E-03 | 5.2005E-06 | 0 |
| 10 | 0.0041665 | -2.0024E-02 | -1.2855E-03 | -3.7156E-03 | 2.8539E-04 | -1.1246E-04 | 5.3241E-05 | 0 |
| 11 | -100 | 4.4025E-03 | -1.3828E-02 | 9.52E-04 | 9.2446E-05 | 1.7164E-05 | -1.5221E-06 | 0 |
| 12 | -10 | -1.2262E-01 | 7.0584E-02 | -3.9166E-02 | 1.4056E-02 | -2.7121E-03 | 2.5635E-04 | -1.0805E-05 |
| 13 | -5.608 | -7.771E-02 | 4.2199E-02 | -1.9181E-02 | 5.9731E-03 | -1.2198E-03 | 1.5391E-04 | -1.0798E-05 |

| surface | A18 |
|---|---|
| 2 | 0 |
| 3 | 0 |
| 4 | 0 |
| 5 | 0 |
| 6 | 0 |
| 7 | 0 |
| 8 | 0 |
| 9 | 0 |
| 10 | 0 |
| 11 | 0 |
| 12 | 1.0359E-07 |
| 13 | 3.1868E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.32 | mm | 0.0266 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -5.66 | mm | 0.0453 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.33 | mm | 0.0826 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.07 | mm | 0.0326 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -12.68 | mm | 0.101 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.41 | mm | 0.0273 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
