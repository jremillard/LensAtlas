# Miniature camera lens, 5 elements, 3.82 mm, f/2.8

- lens: US7826151B2/embodiment-4
- source: US7826151B2
- example: Embodiment 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.82
- f_number: 2.8
- half_field_deg: 32.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Largan Precision Co., Ltd. from the patent "Optical lens system for
taking image". It has 5 elements and 10 aspheric surfaces. The focal length is 3.82 mm at f/2.8,
with a half field of 32.7 degrees.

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
- Half field: 32.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.08 | air | stop |
| 2 | 1.6309 | 0.577 | 1.544 / 55.9 | element 1, asphere |
| 3 | 50 | 0.254 | air | asphere |
| 4 | -6.2659 | 0.567 | 1.632 / 23.4 | element 2, asphere |
| 5 | 6.3845 | 0.595 | air | asphere |
| 6 | -2.63676 | 0.467 | 1.544 / 55.9 | element 3, asphere |
| 7 | -1.53265 | 0.07 | air | asphere |
| 8 | 1.81232 | 0.526 | 1.544 / 55.9 | element 4, asphere |
| 9 | 1.70054 | 0.2 | air | asphere |
| 10 | 3.9358 | 0.456 | 1.53 / 55.8 | element 5, asphere |
| 11 | 1.72941 | 0.5 | air | asphere |
| 12 | infinity | 0.55 | 1.517 / 64.2 |  |
| 13 | infinity | 0.138 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 2 | 0.383732 | 6.52406E-03 | 1.34131E-03 | -1.85615E-02 | 1.55808E-02 | 0 |
| 3 | -1 | -1.26393E-03 | -1.22843E-01 | 1.28473E-01 | -1.44427E-01 | 0 |
| 4 | 20 | -6.25881E-02 | -2.45549E-01 | 2.84382E-01 | -2.31754E-01 | 0 |
| 5 | -2.50576 | 3.71554E-02 | -2.30113E-01 | 2.5806E-01 | -1.52593E-01 | 4.58557E-02 |
| 6 | -7.96225 | 3.10714E-01 | -2.30716E-01 | 8.69199E-02 | -1.27392E-02 | -4.98079E-03 |
| 7 | -0.866242 | 1.94704E-01 | 1.73572E-02 | -3.61995E-02 | 7.2955E-03 | 0 |
| 8 | -3.05074 | -1.23602E-01 | 2.93392E-02 | -6.22203E-03 | 3.66878E-04 | 0 |
| 9 | -2.92204 | -8.94261E-02 | 2.78585E-02 | -1.10412E-02 | 2.14494E-03 | -1.97091E-04 |
| 10 | -20 | -1.51248E-02 | 8.56419E-04 | 3.34632E-04 | 9.81896E-05 | -1.71293E-05 |
| 11 | -7.61011 | -4.62221E-02 | 5.64118E-03 | 6.89247E-04 | -1.1928E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.82 | mm | 0.0153 | printed | TABLE-US-00007 or the text next to it |
| f_element1 | focal length of element 1 in air |  | 3.09 | mm | 0.0247 | printed | TABLE-US-00007 or the text next to it |
| f_element2 | focal length of element 2 in air |  | -4.92 | mm | 0.0394 | printed | TABLE-US-00007 or the text next to it |
| f_element3 | focal length of element 3 in air |  | 5.85 | mm | 0.0468 | printed | TABLE-US-00007 or the text next to it |
| f_element4 | focal length of element 4 in air |  | 76.98 | mm | 0.616 | printed | TABLE-US-00007 or the text next to it |
| f_element5 | focal length of element 5 in air |  | -6.27 | mm | 0.0502 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- The text of the patent does not show blank cells, so it was not clear to which surfaces some
  aspheric terms belong. The arrangement with the sharpest focus was taken.
- A second AI compared the numbers with the text of the patent and found no mistake.
