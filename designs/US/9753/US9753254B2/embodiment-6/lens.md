# Miniature camera lens, 4 elements, 6.39 mm, f/2.8

- lens: US9753254B2/embodiment-6
- source: US9753254B2
- example: Embodiment 6, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.39
- f_number: 2.8
- half_field_deg: 15
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens assembly, image
capturing device, and electronic device". It has 4 elements and 8 aspheric surfaces. The focal
length is 6.39 mm at f/2.8, with a half field of 15 degrees.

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
- Half field: 15.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5 | air | stop |
| 2 | 1.516 | 0.777 | 1.544 / 55.9 | element 1, asphere |
| 3 | -88.981 | 0.284 | air | asphere |
| 4 | -3.088 | 0.279 | 1.639 / 23.5 | element 2, asphere |
| 5 | 5.71 | 1.393 | air | asphere |
| 6 | 14.064 | 0.673 | 1.639 / 23.5 | element 3, asphere |
| 7 | -4.082 | 1.014 | air | asphere |
| 8 | -1.373 | 0.435 | 1.639 / 23.5 | element 4, asphere |
| 9 | -5.757 | 0.329 | air | asphere |
| 10 | infinity | 0.4 | 1.517 / 64.2 |  |
| 11 | infinity | 0.374 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -1.1053 | 3.5535E-02 | 9.8694E-03 | -1.2705E-04 | 1.699E-03 | 1.918E-03 | 0 |
| 3 | 90 | 4.3661E-03 | 6.7219E-03 | -4.1387E-03 | 5.7355E-03 | -3.4432E-03 | 0 |
| 4 | 1.9337 | 3.2186E-01 | -3.5539E-01 | 2.7169E-01 | -1.4385E-01 | 3.0226E-02 | 0 |
| 5 | 31.639 | 3.8264E-01 | -2.9068E-01 | 1.8593E-01 | -6.9527E-02 | -2.1201E-02 | 3.0767E-02 |
| 6 | 75.196 | 7.2609E-02 | -4.5937E-02 | 2.1846E-02 | -1.371E-02 | -1.1498E-03 | 1.951E-03 |
| 7 | -8.5008 | 1.9171E-02 | -1.7054E-02 | -1.6971E-02 | 4.0479E-03 | 5.3699E-04 | 1.1367E-04 |
| 8 | -1.5317 | -2.3156E-01 | 1.0338E-01 | 2.1037E-02 | -3.4804E-03 | -1.6737E-03 | -6.6563E-04 |
| 9 | 7.0704 | -1.9246E-01 | 1.2669E-01 | -2.2055E-02 | 2.0002E-03 | 3.1389E-03 | -1.0014E-03 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.39 | mm | 0.0256 | printed | TABLE-US-00013 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.75 | mm | 0.022 | printed | TABLE-US-00013 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.1 | mm | 0.051 | printed | TABLE-US-00013 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.02 | mm | 0.0402 | printed | TABLE-US-00013 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -2.94 | mm | 0.0235 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
