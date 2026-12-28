# Telephoto lens, 4 elements, 18.29 mm, f/3.58

- lens: US12541080B2/embodiment-5
- source: US12541080B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: telephoto lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.29
- f_number: 3.58
- half_field_deg: 10.1
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly wherein
a total number of lens elements is four, imaging apparatus and electronic device". It has 4 elements
and 8 aspheric surfaces. The focal length is 18.29 mm at f/3.58, with a half field of 10.1 degrees.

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
- Half field: 10.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.65 | air | stop |
| 2 | 4.5759 | 1.579 | 1.545 / 56.1 | element 1, asphere |
| 3 | -31.6782 | 0.48 | air | asphere |
| 4 | -3.0395 | 1.294 | 1.581 / 40.9 | element 2, asphere |
| 5 | -20.8124 | 0.736 | air | asphere |
| 6 | 2.6974 | 0.992 | 1.545 / 56.1 | element 3, asphere |
| 7 | 3.3062 | 0.317 | air | asphere |
| 8 | infinity | 0.457 | air |  |
| 9 | -16.8798 | 0.873 | 1.66 / 20.4 | element 4, asphere |
| 10 | -14.3478 | 6.411 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 5.711 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.582688 | 5.9209059E-04 | -5.2457203E-05 | -5.7287339E-05 | 1.5212522E-05 | -2.3934291E-06 | 7.9429732E-08 | 0 |
| 3 | 61.3246 | 1.1269413E-02 | -3.3332326E-03 | 6.4755958E-04 | -7.5631061E-05 | 2.5028321E-06 | -1.4385882E-07 | 3.3545549E-08 |
| 4 | -9.23614 | 9.6087453E-03 | -3.5029121E-03 | 1.0437721E-03 | -2.2445076E-04 | 3.4864898E-05 | -3.5578335E-06 | 1.7536396E-07 |
| 5 | 49.7318 | 8.5849364E-03 | -8.9874746E-04 | -5.4391621E-04 | 2.3541327E-04 | -3.9298553E-05 | 3.2212525E-06 | -1.0292131E-07 |
| 6 | -5.42758 | -1.2796773E-02 | 6.0871867E-03 | -1.5217425E-03 | -8.8932059E-05 | 1.1493457E-04 | -2.0939192E-05 | 1.3291107E-06 |
| 7 | -10.9571 | -2.8345588E-02 | 1.6325144E-02 | -5.7968838E-03 | 1.2239989E-03 | -1.6340031E-04 | 1.5551001E-05 | -9.5002325E-07 |
| 9 | -16.8855 | -4.0585038E-02 | 1.5095531E-02 | -4.2486616E-03 | 6.7292541E-04 | -6.1371381E-05 | 4.4648462E-06 | -5.0202693E-07 |
| 10 | -99 | -2.0932339E-02 | 7.1750539E-03 | -2.0843359E-03 | 3.6917695E-04 | -3.5474431E-05 | 1.0116574E-06 | 4.8413197E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.29 | mm | 0.0732 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.45 | mm | 0.0596 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.29 | mm | 0.0503 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 17.07 | mm | 0.137 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 127.46 | mm | 1.02 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
