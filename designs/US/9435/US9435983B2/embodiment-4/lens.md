# Miniature camera lens, 6 elements, 4.1 mm, f/1.7

- lens: US9435983B2/embodiment-4
- source: US9435983B2
- example: Embodiment 4, TABLE-US-00009 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.1
- f_number: 1.7
- half_field_deg: 35.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.1 mm at f/1.7, with a half field of 35.3 degrees.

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
- Half field: 35.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.817 | 0.802 | 1.544 / 55.9 | element 1, asphere |
| 2 | 29.842 | 0.035 | air | asphere |
| 3 | infinity | 0.027 | air | stop |
| 4 | 3.072 | 0.304 | 1.639 / 23.5 | element 2, asphere |
| 5 | 1.662 | 0.288 | air | asphere |
| 6 | 6.373 | 0.658 | 1.544 / 55.9 | element 3, asphere |
| 7 | 41.578 | 0.07 | air | asphere |
| 8 | 15.564 | 0.461 | 1.639 / 23.5 | element 4, asphere |
| 9 | 7.716 | 0.273 | air | asphere |
| 10 | 2.385 | 0.504 | 1.544 / 55.9 | element 5, asphere |
| 11 | 4.04 | 0.321 | air | asphere |
| 12 | 3.639 | 0.534 | 1.544 / 55.9 | element 6, asphere |
| 13 | 1.622 | 0.35 | air | asphere |
| 14 | infinity | 0.3 | 1.517 / 64.2 |  |
| 15 | infinity | 0.189 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.020413 | 1.98E-03 | -2.1824E-02 | 5.5066E-02 | -6.8455E-02 | 3.9819E-02 | -9.2346E-03 | 0 |
| 2 | 8.5838 | -1.5474E-01 | 3.7877E-01 | -4.9756E-01 | 3.7956E-01 | -1.5791E-01 | 2.6861E-02 | 0 |
| 4 | -40.271 | -1.6443E-01 | 3.9385E-01 | -5.1203E-01 | 3.9244E-01 | -1.5769E-01 | 2.4416E-02 | 0 |
| 5 | -12.872 | 1.1666E-01 | -2.3851E-01 | 4.7733E-01 | -5.5333E-01 | 3.4824E-01 | -8.5574E-02 | 0 |
| 6 | -37.622 | -1.3413E-02 | -2.2469E-02 | 2.6695E-02 | -4.7173E-02 | 3.104E-02 | -2.5096E-04 | 0 |
| 7 | -90 | -7.4026E-02 | 6.7851E-02 | -1.0023E-01 | -1.0844E-01 | 3.021E-01 | -2.1076E-01 | 4.8768E-02 |
| 8 | -90 | -1.3987E-01 | 2.3682E-01 | -4.3391E-01 | 4.0368E-01 | -1.669E-01 | 2.0973E-02 | 0 |
| 9 | -6.3342 | -2.0514E-01 | 2.6373E-01 | -2.9979E-01 | 2.1865E-01 | -8.0623E-02 | 1.1469E-02 | 0 |
| 10 | -18.395 | -3.6915E-02 | 3.1147E-02 | -8.2651E-02 | 5.1503E-02 | -1.7897E-02 | 2.7803E-03 | 0 |
| 11 | -86.485 | -1.3136E-02 | 1.3736E-02 | -2.6701E-02 | 1.111E-02 | -1.7318E-03 | 8.6846E-05 | 0 |
| 12 | -0.56459 | -3.6519E-01 | 1.9177E-01 | -5.8936E-02 | 1.3467E-02 | -2.2598E-03 | 2.3247E-04 | -1.0458E-05 |
| 13 | -1.0924 | -2.9045E-01 | 1.664E-01 | -7.4927E-02 | 2.2649E-02 | -4.1739E-03 | 4.174E-04 | -1.7201E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.1 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.52 | mm | 0.0282 | printed | TABLE-US-00009 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.18 | mm | 0.0494 | printed | TABLE-US-00009 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.74 | mm | 0.11 | printed | TABLE-US-00009 or the text next to it |
| f_element4 | focal length of element 4 in air |  | -24.51 | mm | 0.196 | printed | TABLE-US-00009 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 9.67 | mm | 0.0774 | printed | TABLE-US-00009 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -5.93 | mm | 0.0474 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
