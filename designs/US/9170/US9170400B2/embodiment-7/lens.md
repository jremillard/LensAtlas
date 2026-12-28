# Miniature camera lens, 6 elements, 4.84 mm, f/2

- lens: US9170400B2/embodiment-7
- source: US9170400B2
- example: Embodiment 7, TABLE-US-00018 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.84
- f_number: 2
- half_field_deg: 41.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by LARGAN PRECISION CO., LTD. from the patent "Photographing optical lens
assembly, image capturing unit and mobile device". It has 6 elements and 12 aspheric surfaces. The
focal length is 4.84 mm at f/2, with a half field of 41.7 degrees.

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
- Half field: 41.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.28 | air | stop |
| 2 | 2.741 | 0.618 | 1.547 / 53.6 | element 1, asphere |
| 3 | 7.97 | 0.619 | air | asphere |
| 4 | -31.686 | 0.431 | 1.632 / 23.4 | element 2, asphere |
| 5 | 4.949 | 0.104 | air | asphere |
| 6 | 4.974 | 0.909 | 1.535 / 56.3 | element 3, asphere |
| 7 | 14.759 | 0.271 | air | asphere |
| 8 | 10.936 | 0.901 | 1.544 / 55.9 | element 4, asphere |
| 9 | -1.395 | 0.215 | air | asphere |
| 10 | -1.268 | 0.77 | 1.535 / 56.3 | element 5, asphere |
| 11 | -1.105 | 0.121 | air | asphere |
| 12 | 9.406 | 0.45 | 1.544 / 55.9 | element 6, asphere |
| 13 | 0.988 | 0.8 | air | asphere |
| 14 | infinity | 0.37 | 1.517 / 64.2 |  |
| 15 | infinity | 0.659 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 1.1894 | -4.183E-03 | 1.1674E-03 | -2.6291E-03 | 2.3174E-05 | 9.6426E-04 | -6.3898E-04 |
| 3 | -1 | -4.3502E-03 | -1.1656E-03 | -2.6377E-03 | -1.1748E-03 | 1.1787E-03 | -8.7615E-04 |
| 4 | -2.8241 | -5.3486E-02 | -9.9723E-04 | -4.5181E-03 | 1.1027E-03 | 1.6486E-04 | -9.1477E-04 |
| 5 | -18.557 | -1.9885E-02 | -1.1456E-03 | 1.6439E-03 | -3.9212E-04 | -1.3484E-04 | 4.8149E-05 |
| 6 | -20 | 5.9208E-03 | -1.8172E-03 | 5.9219E-04 | -3.413E-04 | 5.774E-05 | -3.1551E-06 |
| 7 | -20 | -2.0869E-02 | -1.4477E-03 | -4.4271E-05 | -7.0326E-05 | 1.1669E-05 | 0 |
| 8 | 3 | -1.0764E-02 | -5.669E-04 | -1.0202E-03 | 4.7387E-04 | -5.8894E-05 | 9.0138E-07 |
| 9 | -3.2142 | 8.7832E-03 | 2.2083E-03 | 1.5323E-04 | -2.0517E-05 | -1.0967E-05 | 0 |
| 10 | -3.5823 | 2.5685E-02 | 7.1069E-04 | -9.5757E-04 | 4.4542E-05 | 1.0023E-05 | -1.5157E-06 |
| 11 | -4.9767 | -1.5327E-02 | 3.8435E-03 | -1.1227E-03 | 1.5192E-04 | -9.523E-07 | -4.688E-07 |
| 12 | -1 | -5.9943E-02 | 8.5393E-04 | 8.5283E-04 | -3.5958E-05 | -4.3277E-06 | 3.2689E-07 |
| 13 | -4.6903 | -2.6396E-02 | 3.6658E-03 | -3.3633E-04 | 1.506E-05 | -2.8632E-07 | 8.3539E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.84 | mm | 0.0194 | printed | TABLE-US-00018 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 7.33 | mm | 0.0586 | printed | TABLE-US-00018 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.74 | mm | 0.0539 | printed | TABLE-US-00018 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 13.59 | mm | 0.109 | printed | TABLE-US-00018 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 2.33 | mm | 0.0186 | printed | TABLE-US-00018 or the text next to it |
| f_element5 | focal length of element 5 in air |  | 6.08 | mm | 0.0486 | printed | TABLE-US-00018 or the text next to it |
| f_element6 | focal length of element 6 in air |  | -2.07 | mm | 0.0166 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
