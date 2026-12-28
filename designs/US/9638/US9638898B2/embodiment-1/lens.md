# Miniature camera lens, 5 elements, 4.109 mm, f/2.2

- lens: US9638898B2/embodiment-1
- source: US9638898B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.109
- f_number: 2.2
- half_field_deg: 34.89
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 4.109 mm at f/2.2, with a half field of 34.89 degrees.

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
- Half field: 34.893 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.17 | air | stop in the patent, stop |
| 2 | 2.1489 | 0.645 | 1.535 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -8.2149 | 0.023 | air | 2 in the patent, asphere |
| 4 | 4.2662 | 0.302 | 1.614 / 25.577 | 3 in the patent, element 2, asphere |
| 5 | 1.6236 | 0.4023 | air | 4 in the patent, asphere |
| 6 | 4.5097 | 0.4861 | 1.535 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | 21.1852 | 0.5365 | air | 6 in the patent, asphere |
| 8 | 3.9426 | 0.6314 | 1.535 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 1.9422 | 0.2267 | air | 8 in the patent, asphere |
| 10 | 0.9975 | 0.5925 | 1.535 / 56.16 | 9 in the patent, element 5, asphere |
| 11 | 1.0772 | 0.35 | air | 10 in the patent, asphere |
| 12 | infinity | 0.3 | 1.517 / 64.198 | 11 in the patent |
| 13 | infinity | 0.6068 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.117E-02 | -4.623E-03 | -8.926E-03 | -9.32E-03 | 0 | 0 | 0 |
| 3 | 0 | 1.812E-02 | -7.453E-02 | 3.686E-02 | -1.23E-02 | 0 | 0 | 0 |
| 4 | 0 | -5.379E-02 | 9.387E-03 | -1.272E-02 | 1.637E-02 | 0 | 0 | 0 |
| 5 | 0 | -1.095E-01 | 7.311E-02 | -6.365E-02 | 2.498E-02 | 0 | 0 | 0 |
| 6 | 0 | -2.784E-02 | 1.933E-02 | -7.745E-03 | -3.34E-03 | 2.097E-03 | 3.267E-03 | -1.046E-03 |
| 7 | 0 | -3.851E-02 | -2.759E-02 | 2.542E-02 | -2.442E-04 | -6.72E-03 | 1.522E-03 | 1.236E-03 |
| 8 | 0 | 1.232E-02 | -7.016E-02 | 3.997E-02 | -2.197E-02 | 4.515E-03 | 0 | 0 |
| 9 | -36.49 | 3.099E-02 | -1.798E-02 | 4.675E-04 | -2.736E-04 | 0 | 0 | 0 |
| 10 | -5.604 | -9.334E-02 | -4.533E-03 | 1.187E-02 | -6.781E-04 | -6.982E-04 | -1.354E-04 | 5.108E-05 |
| 11 | -4.108 | -8.296E-02 | 1.695E-02 | -2.682E-03 | 3.04E-04 | -1.981E-05 | -5.846E-06 | 9.419E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.109 | mm | 0.0164 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.24 | mm | 0.0259 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.422 | mm | 0.0354 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 10.555 | mm | 0.0844 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -8.007 | mm | 0.0641 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.973 | mm | 0.0558 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.893 deg | 2.856 | mm | 0.0571 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
- **Doubtful value** `f_element2` (calculated -4.46297): patent's single-lens focal lengths are
  about 0.4% (crown) to 0.9% (flint) shorter than d-line values, as for a reference near 555 nm; the
  flint f2 therefore misses.
