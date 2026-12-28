# Wide-angle lens, 6 elements, 1.91 mm, f/2.35

- lens: US9176300B2/embodiment-6
- source: US9176300B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.91
- f_number: 2.35
- half_field_deg: 63.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, imaging
device and vehicle photographing device". It has 6 elements and 12 aspheric surfaces. The focal
length is 1.91 mm at f/2.35, with a half field of 63.4 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 63.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.882 | 0.507 | 1.544 / 55.9 | element 1, asphere |
| 2 | 1.754 | 2.275 | air | asphere |
| 3 | -3.891 | 1.798 | 1.544 / 55.9 | element 2, asphere |
| 4 | -13.738 | 1.381 | air | asphere |
| 5 | infinity | -0.332 | air | stop |
| 6 | 2.002 | 1.38 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.853 | 0.746 | air | asphere |
| 8 | -5.594 | 0.5 | 1.639 / 23.5 | element 4, asphere |
| 9 | 5.266 | 0.05 | air | asphere |
| 10 | 2.976 | 2.206 | 1.486 / 85.2 | element 5, asphere |
| 11 | -1.995 | 0.1 | air | asphere |
| 12 | -5.677 | 0.4 | 1.639 / 23.5 | element 6, asphere |
| 13 | 10.192 | 0.25 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 1.438 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 15.167 | 1.6294E-03 | -2.2311E-04 | 1.2901E-05 | -2.4649E-07 | 0 | 0 |
| 2 | -1.042 | 1.0245E-02 | 2.3613E-03 | -2.4005E-04 | -3.5303E-05 | 0 | 0 |
| 3 | 1.55 | -6.5943E-03 | -1.0275E-04 | 8.5458E-04 | -5.9943E-05 | 0 | 0 |
| 4 | -7.6781 | -1.0128E-02 | 6.1671E-03 | -9.8435E-04 | 2.9262E-04 | 0 | 0 |
| 6 | -1.0273 | 5.6187E-03 | 7.0422E-03 | -2.4744E-03 | 9.7123E-04 | 0 | 0 |
| 7 | 6.8274 | 2.3979E-02 | -1.6033E-03 | 1.6804E-03 | 5.0304E-04 | 0 | 0 |
| 8 | -18.956 | -8.3997E-03 | -5.3181E-02 | 2.9816E-02 | -1.237E-02 | 0 | 0 |
| 9 | 9.6588 | 6.1623E-03 | -2.2852E-02 | 9.0722E-03 | -2.5546E-03 | 0 | 0 |
| 10 | -15.354 | 5.605E-02 | -1.2566E-02 | 2.2721E-03 | -1.5623E-04 | 0 | 0 |
| 11 | -0.71606 | 2.652E-02 | -5.0905E-03 | -2.8501E-06 | 4.1262E-04 | 0 | 0 |
| 12 | 7.9329 | -4.9816E-02 | 9.8813E-03 | -5.3725E-03 | 7.3457E-04 | 2.6745E-04 | -1.7561E-05 |
| 13 | 8.4762 | -6.046E-02 | 1.1864E-02 | -1.2136E-03 | -9.8816E-05 | 1.1174E-04 | -7.4617E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.91 | mm | 0.00764 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.64 | mm | 0.0291 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -10.66 | mm | 0.0853 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.8 | mm | 0.051 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.17 | mm | 0.0334 | printed | TABLE-US-00015 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 2.88 | mm | 0.023 | printed | TABLE-US-00015 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.65 | mm | 0.0452 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
