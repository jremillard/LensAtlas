# Miniature camera lens, 5 elements, 4.073 mm, f/2.4

- lens: US9638898B2/embodiment-3
- source: US9638898B2
- example: Embodiment 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.073
- f_number: 2.4
- half_field_deg: 35.07
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 4.073 mm at f/2.4, with a half field of 35.07 degrees.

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
- Half field: 35.068 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.13 | air | stop in the patent, stop |
| 2 | 2.17467 | 0.602 | 1.535 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -6.92385 | 0.0235 | air | 2 in the patent, asphere |
| 4 | 4.00254 | 0.2874 | 1.614 / 25.577 | 3 in the patent, element 2, asphere |
| 5 | 1.56802 | 0.397 | air | 4 in the patent, asphere |
| 6 | 6.60849 | 0.4259 | 1.535 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -197.973 | 0.5703 | air | 6 in the patent, asphere |
| 8 | 3.7303 | 0.5753 | 1.535 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 2.5658 | 0.2925 | air | 8 in the patent, asphere |
| 10 | 1.1317 | 0.6042 | 1.535 / 56.16 | 9 in the patent, element 5, asphere |
| 11 | 1.0732 | 0.31 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.517 / 64.198 | 11 in the patent |
| 13 | infinity | 0.6559 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.275E-02 | -5.843E-04 | -2.539E-02 | -1.798E-03 | 0 | 0 | 0 |
| 3 | 0 | 2.199E-02 | -8.795E-02 | 5.423E-02 | -1.989E-02 | 0 | 0 | 0 |
| 4 | 0 | -6.964E-02 | 1.447E-02 | -3.991E-03 | 1.284E-02 | 0 | 0 | 0 |
| 5 | 0 | -1.369E-01 | 8.867E-02 | -7.082E-02 | 2.302E-02 | 0 | 0 | 0 |
| 6 | 0 | -4.238E-02 | 1.425E-02 | -7.989E-03 | 2.17E-03 | 2.933E-03 | 3.166E-03 | -1.031E-03 |
| 7 | 0 | -5.406E-02 | -3.648E-02 | 3.714E-02 | -4.356E-03 | -9.307E-03 | 5.989E-03 | 1.21E-03 |
| 8 | 0 | 1.986E-02 | -7.393E-02 | 3.961E-02 | -2.114E-02 | 4.328E-03 | 0 | 0 |
| 9 | -49.87 | 4.32E-02 | -3.016E-02 | 3.442E-03 | -8.343E-04 | 0 | 0 | 0 |
| 10 | -5.644 | -9.994E-02 | -8.475E-03 | 1.463E-02 | -8.973E-04 | -8.734E-04 | -1.346E-04 | 5.922E-05 |
| 11 | -3.842 | -9.005E-02 | 1.979E-02 | -3.244E-03 | 3.793E-04 | -9.497E-06 | -8.528E-06 | 9.805E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.073 | mm | 0.0163 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.155 | mm | 0.0252 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.356 | mm | 0.0348 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.92 | mm | 0.0954 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -18.502 | mm | 0.148 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 14.828 | mm | 0.119 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.068 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated -4.39603): patent's single-lens focal lengths are
  about 0.4% (crown) to 0.9% (flint) shorter than d-line values, as for a reference near 555 nm; the
  flint f2 therefore misses.
