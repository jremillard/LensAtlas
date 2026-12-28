# Infrared lens, 5 elements, 6.01 mm, f/1.34

- lens: US11079570B2/embodiment-2
- source: US11079570B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: infrared lens
- elements: 5
- surfaces: even asphere
- materials: constant index
- configurations: 1
- object: finite
- focal_length_mm: 6.01
- f_number: 1.34
- half_field_deg: 26.6
- wavelength_um: 1.55
- reading: program

## Description

An infrared lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens assembly
and electronic device". It has 5 elements and 10 aspheric surfaces. The focal length is 6.01 mm at
f/1.34, with a half field of 26.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 1.55 um.
- The Abbe number is the one the patent prints, for the d line. No expected value depends on it.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 10000 from surface 1.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 26.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.8 | air | stop |
| 2 | 2.647 | 1.634 | 1.531 / 56 | element 1, asphere |
| 3 | 5.188 | 0.416 | air | asphere |
| 4 | 2.104 | 0.392 | 1.627 / 19.4 | element 2, asphere |
| 5 | 2.212 | 0.567 | air | asphere |
| 6 | infinity | 0.178 | air |  |
| 7 | 4.724 | 0.33 | 1.498 / 56.8 | element 3, asphere |
| 8 | 3.548 | 0.513 | air | asphere |
| 9 | 15.937 | 1.033 | 1.498 / 56.8 | element 4, asphere |
| 10 | -1.609 | 0.264 | air | asphere |
| 11 | -3.173 | 0.25 | 1.521 / 55.9 | element 5, asphere |
| 12 | 2.465 | 0.5 | air | asphere |
| 13 | infinity | 0.21 | 1.501 / 64.2 |  |
| 14 | infinity | 0.693 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -4.4002 | 2.3591E-02 | -1.0747E-03 | -1.6217E-03 | 8.7815E-04 | -2.253E-04 | 2.8153E-05 | -1.5066E-06 |
| 3 | 2.771 | -2.8244E-02 | 5.0777E-03 | -2.6083E-03 | 7.4857E-04 | -1.4095E-04 | 1.6233E-05 | -8.984E-07 |
| 4 | -1.7813 | -1.9213E-02 | 8.5563E-03 | -9.3615E-03 | 3.3539E-03 | -5.9355E-04 | 1.0713E-04 | -9.7015E-06 |
| 5 | -9.3511 | 8.4176E-02 | -7.8887E-02 | 7.252E-02 | -5.4731E-02 | 2.619E-02 | -6.8062E-03 | 7.5287E-04 |
| 7 | -39.58 | -4.1305E-02 | -7.2821E-03 | 9.4984E-03 | -5.6667E-03 | 2.4907E-03 | -8.8716E-04 | 1.2735E-04 |
| 8 | -41.631 | 4.9313E-03 | -7.944E-02 | 7.3015E-02 | -4.4961E-02 | 1.7378E-02 | -3.8474E-03 | 3.6685E-04 |
| 9 | -19.77 | -2.2273E-02 | 2.4805E-02 | -3.3654E-02 | 1.9911E-02 | -7.086E-03 | 1.2344E-03 | -7.3995E-05 |
| 10 | -6.4632 | 3.9723E-02 | -2.2146E-02 | 1.6808E-02 | -6.9767E-03 | 1.4117E-03 | -1.3788E-04 | 5.2646E-06 |
| 11 | -56.574 | -2.0009E-02 | 3.0556E-03 | 3.9856E-03 | -1.559E-03 | 2.3065E-04 | -1.5488E-05 | 3.9506E-07 |
| 12 | -0.5258 | -1.0707E-01 | 3.9509E-02 | -1.1843E-02 | 2.3539E-03 | -2.8372E-04 | 1.8152E-05 | -4.645E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.01 | mm | 0.024 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 8.33 | mm | 0.0666 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 28.71 | mm | 0.23 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | -31.52 | mm | 0.252 | printed | TABLE-US-00003 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.99 | mm | 0.0239 | printed | TABLE-US-00003 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -2.62 | mm | 0.021 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: wavelength.
