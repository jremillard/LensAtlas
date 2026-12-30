# Zoom lens, 7 elements, 28.5 to 118 mm, f/5.6 to 12.8

- lens: US6560035B2/embodiment-2
- source: US6560035B2
- example: Embodiment 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.5 to 118
- f_number: 5.6 to 12.8
- half_field_deg: 37.2 to 10.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 7 elements and 2
aspheric surfaces. The focal length is 28.5 to 118 mm at f/5.6 to 12.8, with a half field of 37.2 to
10.4 degrees. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 1 behind surface 8, as printed in the patent.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d3 | d8 | d12 |
|---|---|---|---|---|---|---|
| 1 | 28.5 | 5.6 | 37.2 | 2.9 | 11.56 | 7.984286 |
| 2 | 70 | 7.8 | 17.1 | 1 | 4.57 | 42.708163 |
| 3 | 105 | 11.2 | 11.6 | 0.4 | 2.92 | 71.2649 |
| 4 | 118 | 12.8 | 10.4 | 0.25 | 2.55 | 81.960279 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.627 | 1.2 | 1.74330 / 49.3 | element 1 |
| 2 | 88.739 | 1.92 | 1.70299 / 29.4 | element 2 |
| 3 | -88.739 | d3 | air |  |
| 4 | 16.422 | 5.11 | 1.48749 / 70.2 | element 3 |
| 5 | -10.291 | 1.5 | 1.84500 / 32.5 | element 4 |
| 6 | -54.987 | 0.3 | air |  |
| 7 | 55.785 | 2.8 | 1.72750 / 40.3 | element 5 |
| 8 | -16.552 | d8 | air | asphere |
| 9 | -62.14 | 2.69 | 1.58547 / 29.9 | element 6, asphere |
| 10 | -23.39 | 4.42 | air |  |
| 11 | -10.028 | 1.4 | 1.77500 / 49.3 | element 7 |
| 12 | -124.701 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 7.0567E-05 | -2.8033E-07 | 3.5E-09 |
| 9 | 0 | 6.9024E-05 | -5.805E-07 | 1.3772E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 70 | mm | 0.28 | printed | lens table of Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 105 | mm | 0.42 | printed | lens table of Embodiment 2 in text.md |
| f_4 | focal length | position 4 | 118 | mm | 0.472 | printed | lens table of Embodiment 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.99 | mm | 0.05 | printed | lens table of Embodiment 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 42.82 | mm | 0.171 | printed | lens table of Embodiment 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 71.53 | mm | 0.286 | printed | lens table of Embodiment 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 82.11 | mm | 0.328 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- A6 of surface 8 is printed as "31 0.28033e-6". The number 31 is a minus sign that was read
  wrongly. With the minus sign rays on the axis meet within 10 micrometers, with a plus sign within
  520.
