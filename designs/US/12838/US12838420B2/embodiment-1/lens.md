# Wide-angle lens, 3 elements, 0.51 mm, f/3.91

- lens: US12838420B2/embodiment-1
- source: US12838420B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.51
- f_number: 3.91
- half_field_deg: 76.6
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens system,
image capturing unit and electronic device". It has 3 elements and 4 aspheric surfaces. The focal
length is 0.51 mm at f/3.91, with a half field of 76.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 15 from surface 1.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 76.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.2 | 1.517 / 64.2 |  |
| 2 | infinity | 0.01 | 1.485 / 53.2 |  |
| 3 | infinity | 0.162 | 1.51 / 63.4 | element 1 |
| 4 | 0.3735 | 0.368 | air | asphere |
| 5 | infinity | 0.071 | air | stop |
| 6 | 0.3599 | 0.315 | 1.54 / 59.7 | element 2, asphere |
| 7 | -0.2606 | 0.118 | air | asphere |
| 8 | -0.332 | 0.255 | 1.697 / 16.3 | element 3, asphere |
| 9 | infinity | 0.01 | 1.485 / 53.2 |  |
| 10 | infinity | 0.3 | 1.517 / 64.2 |  |
| 11 | infinity | 0.01 | 1.485 / 53.2 |  |
| 12 | infinity | 0.1 | 1.517 / 64.2 |  |
| 13 | infinity | 0.069 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 4 | -0.705045 | 6.1294E+00 | 1.19E+01 | 2.6931E+02 | 1.5664E+03 | 1.8653E+04 | 0 |
| 6 | -0.0496304 | -5.2848E+00 | 1.3276E+02 | -4.3633E+03 | 6.7543E+04 | -4.5985E+05 | 0 |
| 7 | -0.423889 | 1.4995E+01 | -9.6878E+01 | 3.8553E+03 | -1.0682E+05 | 1.3028E+06 | -6.0425E+06 |
| 8 | -0.438008 | 1.2919E+01 | -2.5127E+02 | 4.8031E+03 | -1.6958E+05 | 3.2969E+06 | -3.2058E+07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.51 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -0.73 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 0.34 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -0.48 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
