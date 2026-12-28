# Miniature camera lens, 6 elements, 4.39 mm, f/2.15

- lens: US10613297B2/embodiment-3
- source: US10613297B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.39
- f_number: 2.15
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing assembly,
imaging apparatus and electronic device". It has 6 elements and 12 aspheric surfaces. The focal
length is 4.39 mm at f/2.15, with a half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.238 | air | stop |
| 2 | 2.187 | 0.481 | 1.545 / 56.1 | element 1, asphere |
| 3 | 6.844 | 0.15 | air | asphere |
| 4 | 6.018 | 0.273 | 1.642 / 22.5 | element 2, asphere |
| 5 | 5.492 | 0.333 | air | asphere |
| 6 | -24.943 | 0.738 | 1.66 / 20.4 | element 3, asphere |
| 7 | 6.203 | 0.11 | air | asphere |
| 8 | -78.966 | 1 | 1.545 / 56.1 | element 4, asphere |
| 9 | -1.714 | 0.218 | air | asphere |
| 10 | 6.874 | 0.326 | 1.614 / 26 | element 5, asphere |
| 11 | 7.476 | 0.875 | air | asphere |
| 12 | -14.471 | 0.301 | 1.534 / 55.9 | element 6, asphere |
| 13 | 2.286 | 0.3 | air | asphere |
| 14 | infinity | 0.15 | 1.517 / 64.2 |  |
| 15 | infinity | 0.633 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.00011582 | -2.3414E-03 | 9.2808E-03 | -1.5176E-02 | 1.3942E-02 | -8.1587E-03 | -2.0895E-08 | -5.9073E-10 |
| 3 | 19.758 | -7.8117E-02 | 1.8522E-02 | 1.1199E-01 | -2.0101E-01 | 1.235E-01 | -2.7943E-02 | 0 |
| 4 | 23.992 | -1.6128E-01 | 1.1104E-01 | 7.8543E-02 | -2.1307E-01 | 1.3348E-01 | -2.9448E-02 | 0 |
| 5 | -90 | -6.9427E-02 | 8.1053E-03 | 1.9911E-01 | -3.2778E-01 | 2.1049E-01 | -5.9008E-02 | 0 |
| 6 | 83.881 | -1.369E-01 | 1.275E-02 | 7.7215E-02 | -1.7974E-01 | 1.6176E-01 | -7.2756E-02 | 2.2338E-03 |
| 7 | -90 | -7.8992E-03 | -9.8427E-02 | 1.2761E-01 | -7.1056E-02 | 1.6633E-02 | -6.2711E-04 | -2.2155E-04 |
| 8 | 2.6067 | 4.01E-02 | -1.402E-01 | 1.5857E-01 | -8.4941E-02 | 2.1948E-02 | -2.1802E-03 | 0 |
| 9 | -0.69242 | 1.1256E-02 | -3.4758E-02 | 5.5625E-02 | -4.8493E-02 | 2.3126E-02 | -5.7788E-03 | 6.1833E-04 |
| 10 | 11.565 | -1.0251E-01 | 3.7825E-02 | 4.6327E-03 | -1.4268E-02 | 4.6239E-03 | -4.5154E-04 | 0 |
| 11 | 4.6665 | -9.4723E-02 | 4.4249E-02 | -4.1352E-03 | -7.8987E-03 | 3.3964E-03 | -5.1711E-04 | 2.7369E-05 |
| 12 | -6.4215 | -1.4326E-01 | 4.3042E-02 | -5.0854E-03 | -1.5634E-03 | 9.2151E-04 | -1.9136E-04 | 1.4746E-05 |
| 13 | -0.40342 | -1.4089E-01 | 5.0156E-02 | -1.5539E-02 | 3.2714E-03 | -4.2904E-04 | 3.0961E-05 | -9.5491E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.39 | mm | 0.0176 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 5.69 | mm | 0.0455 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -122.75 | mm | 0.982 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -7.46 | mm | 0.0597 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 3.2 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 115.39 | mm | 0.923 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -3.68 | mm | 0.0294 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
