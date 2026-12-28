# Wide-angle lens, 4 elements, 0.82 mm, f/2.04

- lens: US11307385B2/embodiment-7
- source: US11307385B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: wide-angle lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 0.82
- f_number: 2.04
- half_field_deg: 55.2
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by LARGAN PRECISION CO., LTD from the patent "Optical imaging system, image
capturing unit and electronic device". It has 4 elements and 8 aspheric surfaces. The focal length
is 0.82 mm at f/2.04, with a half field of 55.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 400 from surface 1.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 55.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -1.163 | 0.358 | 1.545 / 56.1 | element 1, asphere |
| 2 | 47.953 | 0.835 | air | asphere |
| 3 | infinity | 0.03 | air | stop |
| 4 | 2.015 | 0.493 | 1.534 / 55.9 | element 2, asphere |
| 5 | 0.807 | 0.036 | air | asphere |
| 6 | 0.439 | 0.577 | 1.544 / 56 | element 3, asphere |
| 7 | -0.43 | -0.236 | air | asphere |
| 8 | infinity | 0.266 | air |  |
| 9 | -1.396 | 0.28 | 1.66 / 20.4 | element 4, asphere |
| 10 | 0.829 | 0.43 | air | asphere |
| 11 | infinity | 0.21 | 1.517 / 64.2 |  |
| 12 | infinity | 0.174 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -21.028 | 7.2501E-01 | -1.0015E+00 | 1.1141E+00 | -8.301E-01 | 4.3301E-01 | -1.5204E-01 | 2.4101E-02 |
| 2 | 0 | 2.5719E+00 | -1.0857E+01 | 8.5118E+01 | -4.3663E+02 | 1.2835E+03 | -1.8908E+03 | 1.0662E+03 |
| 4 | -86.71 | 1.1992E+00 | -4.1529E+01 | 5.5321E+02 | -4.2411E+03 | 1.1595E+04 | 0 | 0 |
| 5 | -15.074 | -6.8321E+00 | 4.5307E+01 | -3.9193E+02 | 2.0576E+03 | -5.5956E+03 | 6.0583E+03 | 0 |
| 6 | -5.737 | -1.1039E+00 | 7.821E+00 | -1.0879E+02 | 3.9022E+02 | -4.0842E+02 | 0 | 0 |
| 7 | -7.7728 | 4.641E-01 | -6.2778E+00 | -6.0559E+01 | 5.292E+02 | -1.4298E+03 | 1.3553E+03 | 0 |
| 9 | 0.045562 | 3.4431E+00 | -6.0195E+01 | 2.8808E+02 | -4.3863E+02 | -5.001E+02 | 2.0406E+03 | -1.4991E+03 |
| 10 | -15.403 | -6.8369E-01 | -4.3037E+00 | 3.8697E+01 | -1.1436E+02 | 1.6624E+02 | -1.2082E+02 | 3.5051E+01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 0.82 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -2.08 | mm | 0.0166 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -2.94 | mm | 0.0235 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 0.52 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -0.75 | mm | 0.006 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
