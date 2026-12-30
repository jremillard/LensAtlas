# Video lens, 9 elements, 5.968 to 36.103 mm, f/1.45 to 1.95

- lens: US5100223A/embodiment-4
- source: US5100223A
- example: Fourth embodiment in text.md
- type: video lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: finite
- focal_length_mm: 5.968 to 36.103
- f_number: 1.45 to 1.95
- wavelength_um: 0.5876
- reading: AI

## Description

A video lens by Matsushita Electric Industrial Co., Ltd. from the patent "Zoom lens". It has 9
elements and 2 aspheric surfaces. The focal length is 5.968 to 36.103 mm at f/1.45 to 1.95. The
table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial image of
  the object.

| position | focal length | object distance | F-number | d5 | d10 | d12 | d15 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 5.968 | 2000 | 1.45 | 1 | 15.894 | 8.161 | 2.019 | 0.6163858 |
| 2 | 20.101 | 2000 | not given | 10.58 | 6.314 | 5.942 | 4.238 | 0.6113184 |
| 3 | 36.103 | 2000 | 1.95 | 13.914 | 2.98 | 7.521 | 2.658 | 0.6009716 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.958 | 0.9 | 1.80518 / 25.5 | element 1 |
| 2 | 20.407 | 4.8 | 1.58913 / 61.2 | element 2 |
| 3 | -62.676 | 0.2 | air |  |
| 4 | 15.802 | 2.2 | 1.58913 / 61.2 | element 3 |
| 5 | 30.976 | d5 | air |  |
| 6 | 28.571 | 0.7 | 1.58913 / 61.2 | element 4 |
| 7 | 6.012 | 2.9 | air |  |
| 8 | -8.314 | 0.7 | 1.66672 / 48.4 | element 5 |
| 9 | 7.421 | 2.4 | 1.80518 / 25.5 | element 6 |
| 10 | 118.398 | d10 | air |  |
| 11 | 15.271 | 2.6 | 1.60311 / 60.7 | element 7 |
| 12 | -53.777 | d12 | air | asphere |
| 13 | 14.368 | 0.7 | 1.80518 / 25.5 | element 8 |
| 14 | 6.282 | 4.9 | 1.6779 / 55.5 | element 9 |
| 15 | -23.114 | d15 | air | asphere |
| 16 | infinity | 8 | air |  |
| 17 | infinity | d17 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 12 | -20.73 | 7.483E-05 | -1.188E-07 | 2.112E-08 | -3.638E-10 |
| 15 | 2.509 | 1.085E-04 | 5.003E-07 | -7.835E-08 | 1.158E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.968 | mm | 0.0239 | printed | Fourth embodiment in text.md |
| f_2 | focal length | position 2 | 20.101 | mm | 0.0804 | printed | Fourth embodiment in text.md |
| f_3 | focal length | position 3 | 36.103 | mm | 0.144 | printed | Fourth embodiment in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The spaces are those for an object 2 m in front of surface 1; there the image stays in place
  within 0.02 mm at all positions. The object distance 2000 mm is entered.
- The last two surfaces are a plane plate of 8 mm (filter and window of the camera tube or chip)
  whose index is not printed; it is entered as air. With glass of the index 1.516 the image lies 2.7
  mm further back and the spherical aberration is a little smaller.
- D, E, F and G are the aspheric terms of 4th to 10th order, K the conic constant.
- The table was read by an AI from the text of the patent and traced before it was taken.
