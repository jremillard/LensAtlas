# Wide-angle lens, 6 elements, 3.62 mm, f/2.05

- lens: US9759892B2/embodiment-5
- source: US9759892B2
- example: Embodiment 5, TABLE-US-00012 in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.62
- f_number: 2.05
- half_field_deg: 53
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD. from the patent "Imaging optical lens assembly,
image capturing apparatus and electronic device". It has 6 elements and 4 aspheric surfaces. The
focal length is 3.62 mm at f/2.05, with a half field of 53 degrees.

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
- Half field: 53.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.855 | 0.6 | 1.589 / 61.3 | element 1 |
| 2 | 2.903 | 2.601 | air |  |
| 3 | -13.624 | 3.2 | 1.639 / 23.5 | element 2, asphere |
| 4 | -8.42 | 1.492 | air | asphere |
| 5 | -4.089 | 1.225 | 1.535 / 55.7 | element 3, asphere |
| 6 | -3.793 | -0.401 | air | asphere |
| 7 | infinity | 2.735 | air | stop |
| 8 | 12.725 | 3.46 | 1.729 / 54.5 | element 4 |
| 9 | -3.484 | 0.01 | 1.514 / 38.8 | element 5 |
| 10 | -3.483 | 0.5 | 1.847 / 23.8 | element 6 |
| 11 | -7.064 | 1 | air |  |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 1 | air |  |
| 14 | infinity | 0.5 | 1.517 / 64.2 |  |
| 15 | infinity | 4.672 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | -62.449 | -4.2179E-03 | 3.818E-04 | -4.2989E-05 | 1.7348E-06 |
| 4 | -7.4314 | -1.4953E-03 | 1.7438E-04 | -2.7044E-05 | 4.4527E-06 |
| 5 | 1.4001 | 8.0699E-03 | 5.3549E-04 | 5.8715E-05 | 1.2763E-05 |
| 6 | 1.1118 | 6.9977E-03 | 5.0724E-04 | 1.6698E-06 | 1.8212E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.62 | mm | 0.0145 | printed | TABLE-US-00012 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -6.69 | mm | 0.0535 | printed | TABLE-US-00012 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 27.83 | mm | 0.223 | printed | TABLE-US-00012 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 40.12 | mm | 0.321 | printed | TABLE-US-00012 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 4.12 | mm | 0.033 | printed | TABLE-US-00012 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -8.67 | mm | 0.0694 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
