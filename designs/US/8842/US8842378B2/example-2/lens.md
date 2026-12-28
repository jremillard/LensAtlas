# Miniature camera lens, 4 elements, 4.743 mm, f/2.85

- lens: US8842378B2/example-2
- source: US8842378B2
- example: Example 2, TABLE-US-00002 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.743
- f_number: 2.85
- half_field_deg: 31.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Optical Logic Inc. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 4.743 mm at f/2.85, with a half field of 31.2 degrees.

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
- Half field: 31.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0 | air | stop |
| 2 | 1.663 | 0.6357 | 1.5247 / 56.2 | element 1, asphere |
| 3 | -5.76 | 0.1 | air | asphere |
| 4 | -2.631 | 0.28 | 1.585 / 29 | element 2, asphere |
| 5 | -100 | 1.0989 | air | asphere |
| 6 | -1.682 | 0.5597 | 1.585 / 29 | element 3, asphere |
| 7 | -1.943 | 0.05 | air | asphere |
| 8 | 1.53 | 0.5772 | 1.5247 / 56.2 | element 4, asphere |
| 9 | 1.301 | 0.7 | air | asphere |
| 10 | infinity | 0.3 | 1.51633 / 64.12 |  |
| 11 | infinity | 0.9908 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 1.158218 | -2.443693E-02 | -4.39244E-02 | 5.723048E-02 | -9.506118E-02 | 0 | 0 | 0 |
| 3 | -47.90985 | -4.674993E-02 | -8.525632E-02 | 3.37496E-02 | 1.214815E-02 | 0 | 0 | 0 |
| 4 | 0 | 6.14421E-03 | -7.08952E-02 | 2.941188E-03 | 7.248592E-02 | 5.730934E-02 | -9.076456E-03 | -3.704716E-02 |
| 5 | 0 | 2.446296E-02 | -1.10004E-02 | -2.055485E-02 | 1.198287E-02 | 5.167391E-02 | 4.25975E-02 | -7.234741E-02 |
| 6 | -7.371656 | -1.006393E-01 | -6.249011E-02 | -2.699109E-02 | -5.240785E-02 | -2.755751E-02 | 1.471831E-02 | 7.61302E-03 |
| 7 | 0.7772284 | 2.372029E-02 | -8.258576E-04 | -2.139467E-02 | 2.494698E-03 | 2.103248E-03 | 7.043756E-04 | 5.062604E-04 |
| 8 | -3.766188 | -1.368176E-01 | 3.151324E-02 | 5.962702E-04 | -1.075255E-03 | -4.577329E-05 | 3.324458E-05 | -1.178042E-06 |
| 9 | -2.969849 | -1.365649E-01 | 4.018573E-02 | -5.391275E-03 | -3.644221E-04 | 1.206243E-04 | -7.498908E-06 | -2.564202E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.743 | mm | 0.019 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
