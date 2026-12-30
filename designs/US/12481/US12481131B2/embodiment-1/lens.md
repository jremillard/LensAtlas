# Wide-angle lens, 8 elements, 4.05 mm, f/1.65

- lens: US12481131B2/embodiment-1
- source: US12481131B2
- example: Embodiment 1, TABLE-US-00001 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.05
- f_number: 1.65
- half_field_deg: 51.8
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 2 aspheric surfaces. The focal length
is 4.05 mm at f/1.65, with a half field of 51.8 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 51.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.35 | 1 | 1.583 / 59.4 | element 1 |
| 2 | 3.8 | 2.808 | air |  |
| 3 | 16.31 | 1.182 | 1.846 / 17.9 | element 2 |
| 4 | 30.8 | 1.011 | air |  |
| 5 | -6.7 | 3.908 | 1.518 / 63.5 | element 3 |
| 6 | -7.2 | 0.189 | air |  |
| 7 | infinity | -0.089 | air | stop |
| 8 | 7.66 | 2.782 | 1.729 / 54.7 | element 4 |
| 9 | -5.82 | 0.005 | 1.514 / 38.8 |  |
| 10 | -5.82 | 0.6 | 1.673 / 32.1 | element 5 |
| 11 | 10.62 | 0.233 | air |  |
| 12 | 6.02 | 1.77 | 1.729 / 54.7 | element 6 |
| 13 | 20.78 | 1.392 | air |  |
| 14 | 13.16 | 1.634 | 1.806 / 40.9 | element 7, asphere |
| 15 | -10.26 | 0.116 | air | asphere |
| 16 | -10.94 | 1.298 | 1.893 / 20.4 | element 8 |
| 17 | 31.17 | 1 | air |  |
| 18 | infinity | 0.5 | 1.517 / 64.2 |  |
| 19 | infinity | 1.745 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | -24.376 | -1.0319505E-03 | 1.0054363E-06 | -3.0687909E-05 | 3.3189233E-06 | -8.1315468E-08 |
| 15 | -0.677274 | -4.5411469E-05 | 4.4909574E-05 | -1.383615E-05 | 1.5722116E-06 | -3.6884E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.05 | mm | 0.0162 | printed | TABLE-US-00001 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.93 | mm | 0.0634 | printed | TABLE-US-00001 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 39.53 | mm | 0.316 | printed | TABLE-US-00001 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 111.89 | mm | 0.895 | printed | TABLE-US-00001 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.97 | mm | 0.0398 | printed | TABLE-US-00001 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 11.07 | mm | 0.0886 | printed | TABLE-US-00001 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 7.38 | mm | 0.059 | printed | TABLE-US-00001 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -8.94 | mm | 0.0715 | printed | TABLE-US-00001 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -5.51 | mm | 0.0441 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, conic constants, which surfaces belong to an element.
- **Corrected misprint:** the aspheric term A12 of surface 14 is -8.1315468E-08, not 8.1315468E-08;
  the sign is wrong in the patent. Traced with TrueRay, the light spots from the middle to the edge
  of the field are now 2.1, 2.8, 3.3, 5.5 micrometers (rms radius); with the printed value they are
  2.3, 18, 71, 390. No other single wrong digit, sign or power of ten in the table does as well, and
  the printed focal lengths don't depend on this value.
