# Miniature camera lens, 5 elements, 4.109 mm, f/2.25

- lens: US8953256B2/embodiment-4
- source: US8953256B2
- example: Embodiment 4, TABLE-US-00004 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.109
- f_number: 2.25
- half_field_deg: 34.48
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Kantatsu Co., Ltd. from the patent "Image pickup lens". It has 5 elements
and 10 aspheric surfaces. The focal length is 4.109 mm at f/2.25, with a half field of 34.48
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 2.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.48 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.808 | 0.615 | 1.5346 / 56.16 | element 1, asphere |
| 2 | -4.609 | 0.095 | air | stop, asphere |
| 3 | -2.076 | 0.28 | 1.6355 / 23.91 | element 2, asphere |
| 4 | -87.898 | 0.1 | air | asphere |
| 5 | 1.406 | 0.28 | 1.6142 / 25.58 | element 3, asphere |
| 6 | 1.609 | 0.708 | air | asphere |
| 7 | -2.478 | 0.722 | 1.5346 / 56.16 | element 4, asphere |
| 8 | -0.976 | 0.08 | air | asphere |
| 9 | -11.076 | 0.684 | 1.5094 / 55.87 | element 5, asphere |
| 10 | 1.384 | 0.3 | air | asphere |
| 11 | infinity | 0.3 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.836 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1.012 | -5.78E-02 | 2.505E-02 | -1.502E-01 | 1.673E-01 | -1.624E-01 | 4.658E-02 | 5.975E-03 |
| 2 | 0 | 2.448E-02 | -8.029E-02 | 5.694E-02 | -6.573E-02 | 2.785E-02 | 3.498E-02 | -2.948E-02 |
| 3 | 0 | 3.002E-01 | -3.513E-01 | 3.154E-01 | 7.534E-02 | -4.532E-01 | 4.776E-01 | -1.833E-01 |
| 4 | 0 | -4.328E-03 | 1.188E-02 | 1.635E-02 | -1.876E-02 | 7.223E-02 | -4.961E-02 | -7.962E-03 |
| 5 | 0 | -3.046E-01 | 1.13E-01 | -3.387E-01 | 4.984E-01 | -2.574E-01 | 2.891E-02 | -3.298E-03 |
| 6 | 0 | -1.14E-02 | -2.656E-01 | 2.227E-01 | 2.344E-02 | -9.681E-02 | 3.905E-02 | -3.637E-03 |
| 7 | 0 | 2.716E-02 | 3.535E-03 | -3.212E-02 | 1.371E-01 | -1.822E-01 | 1.072E-01 | -2.633E-02 |
| 8 | -0.6298 | 2.634E-01 | -1.899E-01 | 1.494E-01 | -3.422E-02 | 5.142E-04 | -2.245E-03 | 9.654E-04 |
| 9 | 0 | -5.718E-02 | 9.631E-03 | 1.923E-02 | -1.11E-02 | 2.512E-03 | -2.32E-04 | 2.206E-06 |
| 10 | -8.78 | -8.874E-02 | 4.786E-02 | -2.236E-02 | 7.197E-03 | -1.491E-03 | 1.763E-04 | -9.006E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.109 | mm | 0.0164 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.513 | mm | 0.0201 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.35 | mm | 0.0268 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.582 | mm | 0.0207 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 34.48 deg | 2.87 | mm | 0.0574 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
