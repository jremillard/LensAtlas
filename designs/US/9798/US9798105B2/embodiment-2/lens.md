# Wide-angle lens, 4 elements, 2.12 mm, f/2.8

- lens: US9798105B2/embodiment-2
- source: US9798105B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.12
- f_number: 2.8
- half_field_deg: 68
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 2.12 mm at f/2.8, with a half field of 68 degrees.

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
- Half field: 68.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.052 | 2.348 | 1.535 / 56.3 | element 1, asphere |
| 2 | 3.838 | 1.836 | air | asphere |
| 3 | 16.803 | 2.4 | 1.66 / 20.4 | element 2, asphere |
| 4 | 7.162 | 0.135 | air | asphere |
| 5 | infinity | 0.069 | air | stop |
| 6 | 1.615 | 1.146 | 1.53 / 55.8 | element 3, asphere |
| 7 | -1.338 | 0.051 | air | asphere |
| 8 | 13.791 | 0.539 | 1.634 / 23.8 | element 4, asphere |
| 9 | 1.464 | 0.4 | air | asphere |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.25 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1.941 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -14.837 | 2.6601E-03 | -1.1199E-04 | 2.3359E-06 | -2.0557E-08 |
| 2 | -17.32 | 6.692E-02 | -1.1551E-02 | 3.8673E-03 | 0 |
| 3 | -1 | -1.0518E-02 | 3.5629E-03 | -2.0226E-03 | 1.6303E-04 |
| 4 | 50 | -1.2719E-01 | 1.0308E-01 | -8.5461E-02 | 2.8326E-02 |
| 6 | -2.856 | -7.6862E-02 | 6.0234E-02 | -7.2885E-02 | 0 |
| 7 | -1.7534 | 5.3164E-02 | -1.5099E-01 | 9.5127E-02 | -3.8848E-02 |
| 8 | 1.9139 | -9.3741E-02 | 8.1384E-03 | -2.2526E-03 | 9.8031E-03 |
| 9 | -6.3864 | 1.3086E-02 | 7.1834E-03 | 3.2892E-03 | -1.326E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.12 | mm | 0.00848 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -3.74 | mm | 0.0299 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -20.99 | mm | 0.168 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 1.6 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.63 | mm | 0.021 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
