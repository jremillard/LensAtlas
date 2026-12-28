# Camera lens, 7 elements, 7.76 mm, f/1.6

- lens: US9961244B2/embodiment-3
- source: US9961244B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.76
- f_number: 1.6
- half_field_deg: 21
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by LARGAN PRECISION CO., LTD. from the patent "Optical image capturing system, image
capturing device and electronic device". It has 7 elements and 4 aspheric surfaces. The focal length
is 7.76 mm at f/1.6, with a half field of 21 degrees.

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
- Half field: 21.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.606 / 43.7 | element 1 |
| 2 | 6.704 | 2.22 | air |  |
| 3 | 8.244 | 2.71 | 1.564 / 60.7 | element 2 |
| 4 | -31.646 | 0.57 | air |  |
| 5 | infinity | -0.47 | air | stop |
| 6 | 6.53 | 2.36 | 1.729 / 54.7 | element 3 |
| 7 | 64.295 | 2.42 | air |  |
| 8 | -8.062 | 0.8 | 1.762 / 26.5 | element 4 |
| 9 | 4.329 | 3.77 | 1.804 / 46.5 | element 5 |
| 10 | -10.45 | 0.1 | air |  |
| 11 | 5.909 | 0.839 | 1.639 / 23.5 | element 6, asphere |
| 12 | 4.348 | 0.514 | air | asphere |
| 13 | 2.39 | 0.7 | 1.535 / 55.7 | element 7, asphere |
| 14 | 2.357 | 1 | air | asphere |
| 15 | infinity | 0.7 | 1.517 / 64.2 |  |
| 16 | infinity | 0.403 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 11 | -2.421 | -5.1913E-03 | 9.9875E-04 | -5.7914E-04 | 1.0688E-04 | -1.2067E-05 | 5.6073E-07 |
| 12 | -23.785 | 2.37E-03 | -1.1898E-03 | -7.0983E-05 | 1.4458E-05 | -4.3378E-07 | 2.184E-18 |
| 13 | -6.2139 | -1.3606E-02 | -1.3581E-03 | 3.6059E-04 | -1.6618E-05 | 4.589E-10 | 4.7179E-17 |
| 14 | -4.2672 | -1.3837E-02 | -2.3148E-04 | 1.801E-04 | -9.4221E-06 | -4.5816E-12 | -4.3678E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.76 | mm | 0.031 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -11.07 | mm | 0.0886 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 11.89 | mm | 0.0951 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 9.8 | mm | 0.0784 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -3.6 | mm | 0.051 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 4.29 | mm | 0.0343 | printed | TABLE-US-00006 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -32.6 | mm | 0.261 | printed | TABLE-US-00006 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 49.93 | mm | 0.399 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
