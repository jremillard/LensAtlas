# Miniature camera lens, 5 elements, 4.63 mm, f/3

- lens: US8451545B2/embodiment-3
- source: US8451545B2
- example: Embodiment 3, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.63
- f_number: 3
- half_field_deg: 32.3
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Image capturing optical
system". It has 5 elements and 10 aspheric surfaces. The focal length is 4.63 mm at f/3, with a half
field of 32.3 degrees.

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
- Half field: 32.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.729133 | 0.54 | 1.514 / 56.8 | element 1, asphere |
| 2 | 16.442005 | 0.037 | air | asphere |
| 3 | infinity | 0.08 | air | stop |
| 4 | 3.265483 | 0.286 | 1.634 / 23.8 | element 2, asphere |
| 5 | 1.760378 | 0.459 | air | asphere |
| 6 | 25.055158 | 0.43 | 1.535 / 56.3 | element 3, asphere |
| 7 | -8.400486 | 0.62 | air | asphere |
| 8 | -8.665761 | 1.189 | 1.535 / 56.3 | element 4, asphere |
| 9 | -0.781227 | 0.179 | air | asphere |
| 10 | -1.06701 | 0.317 | 1.535 / 56.3 | element 5, asphere |
| 11 | 1.825101 | 0.5 | air | asphere |
| 12 | infinity | 0.3 | 1.517 / 64.2 |  |
| 13 | infinity | 0.512 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0.862415 | -1.32469E-02 | 5.96622E-04 | 3.43119E-02 | -7.43163E-02 | 7.09845E-02 | -7.90063E-03 |
| 2 | 4.92768 | -5.46509E-02 | 1.24935E-01 | 1.21815E-01 | -2.35931E-01 | -4.36056E-01 | 8.4229E-01 |
| 4 | 1.346 | -2.06564E-01 | 3.23767E-01 | -1.6561E-01 | -3.21635E-01 | 4.46849E-01 | -3.78951E-02 |
| 5 | 2.07884 | -2.11683E-01 | 2.06871E-01 | -2.09521E-01 | 3.68795E-02 | -2.03284E-02 | 2.30111E-02 |
| 6 | -1 | -7.40763E-02 | 6.85553E-03 | 5.65525E-02 | -3.50523E-02 | 1.98654E-02 | -4.6046E-03 |
| 7 | 0.970317 | -8.43509E-02 | 1.71453E-02 | -7.09585E-03 | 1.30637E-02 | 1.22518E-03 | 5.57775E-05 |
| 8 | 28.0474 | -9.65149E-02 | 2.19445E-02 | -2.08034E-02 | -1.32114E-04 | 1.02925E-03 | 4.95682E-05 |
| 9 | -3.95144 | -7.62173E-02 | 3.11453E-02 | -1.2714E-02 | 7.65809E-04 | 4.85576E-04 | -2.40731E-05 |
| 10 | -10.372 | -4.05754E-02 | 3.18238E-03 | 1.71228E-03 | -2.15933E-04 | 9.12582E-06 | -1.12356E-06 |
| 11 | -10.2215 | -3.56613E-02 | 5.43527E-03 | -8.11033E-04 | 2.83883E-05 | 5.43234E-06 | -2.92508E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.63 | mm | 0.0185 | printed | TABLE-US-00006 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.72 | mm | 0.0298 | printed | TABLE-US-00006 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -6.5 | mm | 0.052 | printed | TABLE-US-00006 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 11.82 | mm | 0.0946 | printed | TABLE-US-00006 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 1.53 | mm | 0.0122 | printed | TABLE-US-00006 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -1.21 | mm | 0.00968 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
