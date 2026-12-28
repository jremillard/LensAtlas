# Wide-angle lens, 8 elements, 4.11 mm, f/1.7

- lens: US12481131B2/embodiment-8
- source: US12481131B2
- example: Embodiment 8, TABLE-US-00021 in text.md
- type: wide-angle lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.11
- f_number: 1.7
- half_field_deg: 50.4
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging lens system, image
capturing unit and electronic device". It has 8 elements and 2 aspheric surfaces. The focal length
is 4.11 mm at f/1.7, with a half field of 50.4 degrees.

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
- Half field: 50.4 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 10.66 | 1 | 1.618 / 63.3 | element 1 |
| 2 | 3.85 | 3.959 | air |  |
| 3 | -11.93 | 1.717 | 1.487 / 70.2 | element 2 |
| 4 | -16.05 | 1.724 | air |  |
| 5 | -5.96 | 2.341 | 1.618 / 63.3 | element 3 |
| 6 | -7.36 | 0.678 | air |  |
| 7 | infinity | -0.578 | air | stop |
| 8 | 6.03 | 1.524 | 1.618 / 63.3 | element 4 |
| 9 | 23.95 | 0.005 | 1.514 / 38.8 |  |
| 10 | 23.95 | 0.6 | 1.959 / 17.5 | element 5 |
| 11 | 13.26 | 0.569 | air |  |
| 12 | 5.66 | 1.912 | 1.729 / 54.7 | element 6 |
| 13 | 42.12 | 0.959 | air |  |
| 14 | 14.48 | 1.54 | 1.85 / 30 | element 7, asphere |
| 15 | -7.56 | 0.05 | air | asphere |
| 16 | -10.01 | 0.7 | 1.946 / 17.9 | element 8 |
| 17 | 11.16 | 1 | air |  |
| 18 | infinity | 0.5 | 1.517 / 64.2 |  |
| 19 | infinity | 3.102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | -24.2386 | -1.839648E-03 | -5.6256626E-05 | -3.4513996E-05 | 6.5818113E-06 | -2.624365E-07 |
| 15 | -1.96698 | 2.73974E-04 | -2.9012243E-05 | -4.9014534E-06 | 2.9694918E-06 | -6.0712146E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.11 | mm | 0.0164 | printed | TABLE-US-00021 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -10.32 | mm | 0.0826 | printed | TABLE-US-00021 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -110.3 | mm | 0.882 | printed | TABLE-US-00021 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -140.73 | mm | 1.13 | printed | TABLE-US-00021 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 12.63 | mm | 0.101 | printed | TABLE-US-00021 or the text next to it |
| f_element6 | focal length of element 6 in air |  | 8.78 | mm | 0.0702 | printed | TABLE-US-00021 or the text next to it |
| f_element7 | focal length of element 7 in air |  | 6.03 | mm | 0.0482 | printed | TABLE-US-00021 or the text next to it |
| f_element8 | focal length of element 8 in air |  | -5.49 | mm | 0.0439 | printed | TABLE-US-00021 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -31.88 | mm | 0.255 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: focal lengths of the
  elements, which surfaces belong to an element.
