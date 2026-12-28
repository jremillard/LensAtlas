# Telephoto lens, 5 elements, 8.3 mm, f/2.58

- lens: US11630289B2/embodiment-2
- source: US11630289B2
- example: Embodiment 2, TABLE-US-00004 in text.md
- type: telephoto lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.3
- f_number: 2.58
- half_field_deg: 11.9
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Image capturing lens system, image
capturing unit and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length
is 8.3 mm at f/2.58, with a half field of 11.9 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 11.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.414 | air |  |
| 2 | 9.844 | 2.2 | 1.639 / 23.5 | element 1, asphere |
| 3 | -15.94 | 1.97 | air | asphere |
| 4 | -58.482 | 0.71 | 1.65 / 21.8 | element 2, asphere |
| 5 | 2.792 | 5.034 | air | asphere |
| 6 | infinity | -0.37 | air | stop |
| 7 | 3.299 | 2.027 | 1.569 / 71.3 | element 3, asphere |
| 8 | -9.634 | 2.767 | air | asphere |
| 9 | -4.161 | 2.8 | 1.701 / 14.8 | element 4, asphere |
| 10 | -4.187 | 0.05 | air | asphere |
| 11 | 8.37 | 0.706 | 1.544 / 56 | element 5, asphere |
| 12 | 4.119 | 1 | air | asphere |
| 13 | infinity | 0.21 | 1.517 / 64.2 |  |
| 14 | infinity | 0.503 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 2.144 | 1.1343E-03 | -4.3882E-05 | 5.6591E-06 | -2.3459E-07 | 0 | 0 | 0 |
| 3 | -12.164 | 4.5782E-03 | -4.2809E-04 | 4.9721E-05 | -3.9202E-06 | 1.1627E-07 | 0 | 0 |
| 4 | 90 | -6.1112E-03 | -1.0422E-03 | 5.1482E-04 | -8.9962E-05 | 6.2505E-07 | 1.089E-06 | 0 |
| 5 | -0.3966 | -1.9055E-02 | -1.1592E-03 | 1.8142E-03 | -8.2999E-04 | 1.9367E-04 | -1.8211E-05 | 0 |
| 7 | 1.8245 | -5.5965E-03 | -2.6679E-03 | 2.3114E-03 | -1.574E-03 | 4.7261E-04 | -6.2386E-05 | 0 |
| 8 | -1.6278 | 8.5408E-03 | -8.6474E-04 | 2.05E-03 | -1.085E-03 | 3.0891E-04 | -2.9893E-05 | 0 |
| 9 | 0.40028 | 1.5154E-02 | -4.0856E-03 | 2.962E-03 | -1.6111E-03 | 5.7328E-04 | -1.0918E-04 | 9.076E-06 |
| 10 | 0.2117 | 2.6656E-03 | -2.8539E-03 | 3.035E-03 | -1.8618E-03 | 6.5153E-04 | -1.1641E-04 | 8.2554E-06 |
| 11 | -27.724 | -4.9761E-02 | -1.401E-03 | 3.3701E-03 | -1.7942E-03 | 4.9744E-04 | -5.5854E-05 | -3.948E-07 |
| 12 | -8.3275 | -4.7982E-02 | 6.7439E-03 | -7.3148E-04 | 7.6516E-05 | -2.2494E-05 | 5.4062E-06 | -6.2228E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.3 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 9.86 | mm | 0.0789 | printed | TABLE-US-00004 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.08 | mm | 0.0326 | printed | TABLE-US-00004 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 4.58 | mm | 0.0366 | printed | TABLE-US-00004 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 22.03 | mm | 0.176 | printed | TABLE-US-00004 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -15.83 | mm | 0.127 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
