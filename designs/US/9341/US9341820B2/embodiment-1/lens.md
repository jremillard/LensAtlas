# Miniature camera lens, 5 elements, 9.65 mm, f/1.56

- lens: US9341820B2/embodiment-1
- source: US9341820B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 9.65
- f_number: 1.56
- half_field_deg: 13.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing optical
system, image capturing device and electronic device". It has 5 elements and 10 aspheric surfaces.
The focal length is 9.65 mm at f/1.56, with a half field of 13.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 5.467 | 1.746 | 1.544 / 55.9 | element 1, asphere |
| 2 | 16.567 | 0.051 | air | asphere |
| 3 | infinity | 1.279 | air | stop |
| 4 | -3.648 | 0.5 | 1.65 / 21.5 | element 2, asphere |
| 5 | -7.21 | 0.456 | air | asphere |
| 6 | -4.956 | 0.737 | 1.65 / 21.5 | element 3, asphere |
| 7 | -2.294 | 0.125 | air | asphere |
| 8 | 4.82 | 1.201 | 1.65 / 21.5 | element 4, asphere |
| 9 | 1.392 | 0.146 | air | asphere |
| 10 | 1.855 | 1.86 | 1.535 / 56.3 | element 5, asphere |
| 11 | 7.834 | 1 | air | asphere |
| 12 | infinity | 4 | 2.003 / 28.3 |  |
| 13 | infinity | 1.824 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.8042 | 1.5304E-03 | -8.9542E-05 | -6.7025E-06 | -3.0587E-07 | -2.7294E-08 | 0 | 0 |
| 2 | -47.069 | 8.0598E-04 | -1.4511E-04 | -2.6261E-05 | 1.9556E-07 | 6.3086E-08 | 0 | 0 |
| 4 | -2.6572 | 9.8554E-03 | -2.4941E-03 | 3.3016E-04 | -3.3256E-05 | 2.0053E-06 | -4.6175E-08 | 0 |
| 5 | 0.98435 | 3.0832E-03 | -1.7015E-03 | 1.7285E-04 | 1.4625E-06 | -1.1317E-06 | 5.1055E-08 | 0 |
| 6 | -3.5805 | -1.9891E-02 | 5.088E-03 | -7.3257E-04 | 8.2342E-05 | -5.6132E-06 | 1.6014E-07 | 0 |
| 7 | -5.3871 | -1.2811E-02 | 3.1927E-03 | -2.889E-04 | 7.6028E-06 | 1.5699E-06 | -1.868E-07 | 6.1799E-09 |
| 8 | -1.0392 | 9.3585E-03 | -2.0401E-03 | 1.4093E-04 | -3.1965E-06 | 1.934E-07 | -3.8218E-08 | 0 |
| 9 | -3.375 | 1.0305E-02 | 4.4585E-03 | -2.4466E-03 | 4.4169E-04 | -2.4383E-05 | -1.8018E-06 | 1.7674E-07 |
| 10 | -2.4268 | -1.1912E-02 | 1.5311E-02 | -6.1542E-03 | 1.404E-03 | -1.8755E-04 | 1.4054E-05 | -4.692E-07 |
| 11 | -0.48592 | 3.8325E-03 | -8.7642E-04 | 1.3984E-04 | 9.5682E-05 | -4.8338E-05 | 9.1339E-06 | -5.9032E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 9.65 | mm | 0.0386 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 14.21 | mm | 0.114 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -12.02 | mm | 0.0962 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.92 | mm | 0.0474 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.49 | mm | 0.0279 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
