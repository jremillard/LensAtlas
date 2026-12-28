# Miniature camera lens, 3 elements, 2.571 mm, f/1

- lens: US10007087B2/embodiment-2
- source: US10007087B2
- example: Embodiment 2, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 3
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.571
- f_number: 1
- half_field_deg: 42.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by ABILITY OPTO-ELECTRONICS TECHNOLOGY CO., LTD. from the patent "Optical
image capturing system". It has 3 elements and 6 aspheric surfaces. The focal length is 2.571 mm at
f/1, with a half field of 42.5 degrees.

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
- Half field: 42.4978 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 4.271261931 | 5.258 | 1.661 / 20.4 | element 1, asphere |
| 2 | 1.203848674 | 3.339 | air | asphere |
| 3 | infinity | 0 | air | stop |
| 4 | 5.905952835 | 2.742 | 1.565 / 58 | element 2, asphere |
| 5 | -6.074534252 | 0.664 | air | asphere |
| 6 | 2.430010403 | 3.131 | 1.565 / 58 | element 3, asphere |
| 7 | -2.021197172 | 0.45 | air | asphere |
| 8 | infinity | 0.85 | 1.517 / 64.13 |  |
| 9 | infinity | 0 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.37291 | 4.406133E-06 | 1.980339E-05 | -3.233368E-07 | -2.930434E-09 |
| 2 | -2.181644 | 9.695328E-02 | -3.289736E-03 | -2.54499E-03 | 1.009121E-03 |
| 4 | 3.263455 | -7.614278E-03 | -9.257035E-03 | 5.90094E-03 | -1.648841E-03 |
| 5 | 5.704705 | -3.447282E-02 | 1.055043E-02 | -2.075685E-03 | 1.63472E-04 |
| 6 | -6.959657 | 1.105146E-02 | -4.585929E-03 | 8.335412E-04 | -9.322311E-05 |
| 7 | -6.843423 | 5.766379E-03 | -1.369451E-03 | -3.540751E-05 | 4.816265E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.5713 | mm | 0.0103 | printed | TABLE-US-00003 or the text next to it |
| f_element1 | focal length of element 1 in air |  | -7.999319 | mm | 0.064 | printed | TABLE-US-00003 or the text next to it |
| f_element2 | focal length of element 2 in air |  | 5.760283 | mm | 0.0461 | printed | TABLE-US-00003 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 2.611178 | mm | 0.0209 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.4978 deg | 2.5 | mm | 0.051 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height, distance to the image.
