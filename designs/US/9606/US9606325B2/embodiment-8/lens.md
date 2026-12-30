# Miniature camera lens, 5 elements, 6.01 mm, f/2.84

- lens: US9606325B2/embodiment-8
- source: US9606325B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.01
- f_number: 2.84
- half_field_deg: 20.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 6.01 mm at f/2.84, with a half field of 20.7 degrees.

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
- Half field: 20.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.39 | air | stop |
| 2 | 1.576 | 0.755 | 1.544 / 55.9 | element 1, asphere |
| 3 | -7.189 | 0.047 | air | asphere |
| 4 | 6.145 | 0.25 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.748 | 0.487 | air | asphere |
| 6 | -2.628 | 0.25 | 1.544 / 55.9 | element 3, asphere |
| 7 | -4.606 | 1.334 | air | asphere |
| 8 | -8.46 | 0.415 | 1.639 / 23.5 | element 4, asphere |
| 9 | -3.842 | 0.457 | air | asphere |
| 10 | 7.092 | 0.3 | 1.544 / 55.9 | element 5, asphere |
| 11 | 2.478 | 0.6 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.607 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | -0.34441 | 8.9764E-03 | 1.2167E-02 | -2.2948E-02 | 2.4697E-02 | -1.0205E-02 | 0 |
| 3 | 11.931 | 8.364E-02 | -1.6051E-01 | 2.2945E-01 | -1.6276E-01 | 4.1145E-02 | 0 |
| 4 | -53.276 | 3.7982E-02 | -1.5776E-01 | 3.1342E-01 | -2.3472E-01 | 5.2096E-02 | 0 |
| 5 | -2.5729 | 8.5777E-03 | 9.0547E-02 | -1.5703E-01 | 5.0203E-01 | -3.5029E-01 | 0 |
| 6 | 0.00000062484 | 1.1085E-01 | 1.4175E-02 | 2.1246E-02 | 2.1352E-01 | -1.8757E-01 | 0 |
| 7 | 7.4773 | 1.2268E-01 | 3.08E-02 | 5.7032E-04 | 1.2387E-01 | -9.5695E-02 | 0 |
| 8 | 30.296 | -2.4624E-02 | -4.2625E-02 | 1.0511E-02 | 2.1431E-03 | 2.541E-04 | 0 |
| 9 | -13.446 | -3.6196E-02 | -5.0774E-02 | 3.0767E-02 | -9.8513E-03 | 1.6311E-03 | 0 |
| 10 | -16.711 | -1.382E-01 | 2.7731E-02 | 1.4272E-02 | -8.4474E-03 | 1.1797E-03 | 0 |
| 11 | 0.063209 | -1.9117E-01 | 7.815E-02 | -2.49E-02 | 5.264E-03 | -8.1005E-04 | 6.3812E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.024 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 2.45 | mm | 0.0196 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -3.91 | mm | 0.0313 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -11.77 | mm | 0.0942 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 10.64 | mm | 0.0851 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -7.17 | mm | 0.0574 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table in the patent text leaves out its empty cells. The terms A14 of surfaces 7, 11 are
  placed where the picture is sharp over the whole field.
- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
