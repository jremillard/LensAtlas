# Telephoto lens, 4 elements, 16.45 mm, f/2.8

- lens: US12436364B2/embodiment-6
- source: US12436364B2
- example: Embodiment 6, TABLE-US-00015 in text.md
- type: telephoto lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 16.45
- f_number: 2.8
- half_field_deg: 9.7
- wavelength_um: 0.5876
- reading: program

## Description

A telephoto lens by LARGAN PRECISION CO., LTD. from the patent "Imaging system lens assembly, image
capturing unit and electronic device". It has 4 elements and 6 aspheric surfaces. The focal length
is 16.45 mm at f/2.8, with a half field of 9.7 degrees.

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
- Half field: 9.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.466 | air | stop |
| 2 | 9.2543 | 0.965 | 1.569 / 56 | element 1 |
| 3 | 71.4286 | 0.065 | air |  |
| 4 | 4.2563 | 1.238 | 1.544 / 56 | element 2, asphere |
| 5 | 7.1702 | 0.109 | air | asphere |
| 6 | 5.4609 | 0.845 | 1.614 / 25.6 | element 3, asphere |
| 7 | 2.229 | 0.873 | air | asphere |
| 8 | 3.5631 | 0.565 | 1.566 / 37.4 | element 4, asphere |
| 9 | 5.9627 | 0.59 | air | asphere |
| 10 | infinity | 0.352 | air |  |
| 11 | infinity | 12.912 | 1.516 / 64.1 |  |
| 12 | infinity | 0.51 | air |  |
| 13 | infinity | 0.21 | 1.516 / 64.1 |  |
| 14 | infinity | 0.463 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 4 | -1.67556 | 4.777993E-03 | -3.424698E-04 | 1.722485E-04 | -6.169484E-05 | 1.135825E-05 | -1.126349E-06 | 4.314174E-08 |
| 5 | -5.54703 | 1.446756E-02 | -1.149401E-02 | 9.425541E-03 | -4.831956E-03 | 1.454156E-03 | -2.521044E-04 | 2.200755E-05 |
| 6 | -2.57136 | -4.675965E-03 | -8.828436E-03 | 1.030619E-02 | -5.846834E-03 | 1.998016E-03 | -4.237623E-04 | 5.506934E-05 |
| 7 | 0 | -3.647105E-02 | 1.728773E-03 | 2.2345E-03 | -1.681366E-03 | 5.417231E-04 | -5.203193E-05 | -1.933969E-05 |
| 8 | 0 | -9.408339E-03 | -1.487948E-03 | -5.529327E-04 | 6.229297E-04 | -3.089006E-04 | 1.025564E-04 | -2.356995E-05 |
| 9 | 0 | -5.227196E-04 | -1.493339E-03 | -1.03501E-03 | 1.073378E-03 | -5.792826E-04 | 2.001801E-04 | -4.446778E-05 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 4 | 0 | 0 | 0 |
| 5 | -3.155478E-07 | -8.985464E-08 | 4.88001E-09 |
| 6 | -4.115741E-06 | 1.483177E-07 | -1.334949E-09 |
| 7 | 6.101319E-06 | -5.303549E-07 | 0 |
| 8 | 3.321704E-06 | -2.09057E-07 | 0 |
| 9 | 5.789844E-06 | -3.34871E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 16.45 | mm | 0.0658 | printed | TABLE-US-00015 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 18.59 | mm | 0.149 | printed | TABLE-US-00015 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 16.74 | mm | 0.134 | printed | TABLE-US-00015 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -6.82 | mm | 0.0546 | printed | TABLE-US-00015 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 14.41 | mm | 0.115 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
