# Miniature camera lens, 4 elements, 8.93 mm, f/2.71

- lens: US10306031B2/embodiment-3
- source: US10306031B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.93
- f_number: 2.71
- half_field_deg: 15.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing
assembly, imaging apparatus and electronic device". It has 4 elements and 8 aspheric surfaces. The
focal length is 8.93 mm at f/2.71, with a half field of 15.6 degrees.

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
- Half field: 15.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.573 | air | stop |
| 2 | 2.333 | 1.746 | 1.497 / 81.3 | element 1, asphere |
| 3 | 45.014 | 0.282 | air | asphere |
| 4 | 200 | 0.35 | 1.642 / 22.5 | element 2, asphere |
| 5 | 4.364 | 0.682 | air | asphere |
| 6 | -228.153 | 0.756 | 1.639 / 23.5 | element 3, asphere |
| 7 | -2.821 | 0.2 | air | asphere |
| 8 | -1.117 | 0.422 | 1.614 / 26 | element 4, asphere |
| 9 | -2.043 | 3.8 | air | asphere |
| 10 | infinity | 0.21 | 1.617 / 64.2 |  |
| 11 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.40757 | -7.3272E-04 | 2.0606E-03 | -2.814E-03 | 9.91E-04 | -2.0853E-04 | 0 | 0 |
| 3 | 90 | 4.9484E-02 | -3.9739E-02 | -8.9969E-03 | 1.2248E-02 | -3.6259E-03 | 3.7141E-04 | 0 |
| 4 | -90 | 1.7161E-01 | -1.5337E-01 | 9.3862E-02 | -4.6353E-02 | 1.485E-02 | -1.7696E-03 | 0 |
| 5 | 10.006 | 1.1922E-01 | -1.0576E-01 | 2.6762E-02 | 3.7538E-02 | -3.9876E-02 | 1.1995E-02 | 0 |
| 6 | -90 | -6.4318E-02 | -1.3826E-02 | -6.3272E-02 | 7.6501E-02 | -5.3732E-02 | 1.4729E-02 | 0 |
| 7 | 2.1907 | -5.0907E-02 | 2.8708E-02 | -6.637E-02 | 6.9334E-02 | -3.3311E-02 | 7.0141E-03 | 0 |
| 8 | -0.51087 | 1.3009E-01 | 4.1305E-02 | -1.0991E-01 | 1.1031E-01 | -5.8855E-02 | 1.801E-02 | -2.2589E-03 |
| 9 | 0.22842 | 9.8594E-02 | 1.0112E-02 | -4.2466E-02 | 3.2384E-02 | -1.4593E-02 | 3.8247E-03 | -4.2467E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.93 | mm | 0.0357 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 4.88 | mm | 0.039 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.96 | mm | 0.0557 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.47 | mm | 0.0358 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -4.86 | mm | 0.0389 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
