# Miniature camera lens, 6 elements, 4.21 mm, f/2.24

- lens: US9195030B2/embodiment-3
- source: US9195030B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.21
- f_number: 2.24
- half_field_deg: 38.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly,
imaging device and mobile terminal". It has 6 elements and 12 aspheric surfaces. The focal length is
4.21 mm at f/2.24, with a half field of 38.7 degrees.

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
- Half field: 38.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.321 | air | stop |
| 2 | 1.521 | 0.361 | 1.544 / 55.9 | element 1, asphere |
| 3 | 1.81 | 0.226 | air | asphere |
| 4 | 1.817 | 0.355 | 1.544 / 55.9 | element 2, asphere |
| 5 | 3.674 | 0.155 | air | asphere |
| 6 | 457.919 | 0.352 | 1.544 / 55.9 | element 3, asphere |
| 7 | -2.673 | 0.123 | air | asphere |
| 8 | -1.347 | 0.844 | 1.64 / 23.3 | element 4, asphere |
| 9 | -3.939 | 0.117 | air | asphere |
| 10 | 2.001 | 0.5 | 1.544 / 55.9 | element 5, asphere |
| 11 | 5.733 | 0.834 | air | asphere |
| 12 | 13.982 | 0.38 | 1.544 / 55.9 | element 6, asphere |
| 13 | 2.035 | 0.5 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.295 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.54726 | -2.4761E-02 | -7.3143E-02 | 3.395E-01 | -7.1651E-01 | 7.2937E-01 | -3.0317E-01 | 0 |
| 3 | 1.3077 | -1.1839E-01 | -2.0234E-03 | 1.1113E-01 | -3.2925E-01 | 3.3859E-01 | -2.0969E-01 | 0 |
| 4 | -6.1311 | -3.0212E-02 | 8.6577E-03 | -5.8136E-01 | 1.3202E+00 | -1.6418E+00 | 7.2561E-01 | 0 |
| 5 | -17.438 | -8.5933E-02 | -1.8836E-01 | 4.5294E-02 | -1.4841E-01 | 2.2212E-01 | -4.8987E-03 | 0 |
| 6 | -2.1551 | -1.3194E-01 | -4.474E-02 | -2.8077E-01 | 2.3831E-01 | 3.5278E-01 | -2.791E-01 | 0 |
| 7 | -8.2908 | -8.0639E-02 | -1.105E-01 | 1.6801E-01 | -2.6626E-02 | -6.2682E-02 | 3.6509E-02 | 0 |
| 8 | -0.94518 | 1.1101E-01 | -2.1823E-01 | 5.8895E-01 | -8.0051E-01 | 5.4346E-01 | -1.4081E-01 | 2.2916E-05 |
| 9 | -0.48701 | -8.8554E-02 | 1.705E-01 | -1.332E-01 | 7.5254E-02 | -2.3208E-02 | 2.7275E-03 | 6.8951E-06 |
| 10 | -14.579 | 4.1595E-02 | -6.0384E-02 | 3.9784E-02 | -1.5741E-02 | 3.6146E-03 | -4.4886E-04 | 0 |
| 11 | -2.8676 | 4.6531E-02 | -6.0074E-02 | 3.3119E-02 | -1.0411E-02 | 1.8754E-03 | -1.789E-04 | 0 |
| 12 | 24.836 | -1.7891E-01 | 1.0689E-01 | -4.8477E-02 | 1.4423E-02 | -2.4341E-03 | 2.1147E-04 | -7.3929E-06 |
| 13 | -9.7908 | -9.2937E-02 | 4.6012E-02 | -1.7379E-02 | 4.2118E-03 | -6.2793E-04 | 5.1901E-05 | -1.789E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.21 | mm | 0.0168 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 12.17 | mm | 0.0974 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 6.19 | mm | 0.0495 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.89 | mm | 0.0391 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.67 | mm | 0.0294 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 5.39 | mm | 0.0431 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -4.43 | mm | 0.0354 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
