# Zoom lens, 7 elements, 28.5 to 118 mm, f/5.6 to 12.8

- lens: US6560035B2/embodiment-1
- source: US6560035B2
- example: Embodiment 1, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 28.5 to 118
- f_number: 5.6 to 12.8
- half_field_deg: 36.9 to 10.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 7 elements and 3
aspheric surfaces. The focal length is 28.5 to 118 mm at f/5.6 to 12.8, with a half field of 36.9 to
10.4 degrees. The table gives 5 positions.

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
| 1 | 28.5 | 5.6 | 36.9 | 2.9 | 11.62 | 7.99985 |
| 2 | 35 | 7.9 | 31.8 | 2.9 | 8.96 | 14.296844 |
| 3 | 70 | 7.7 | 17 | 0.25 | 4.99 | 41.272395 |
| 4 | 105 | 11.1 | 11.6 | 0.25 | 2.82 | 71.794572 |
| 5 | 118 | 12.8 | 10.4 | 0.25 | 2.34 | 83.193898 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -18.55 | 1.2 | 1.78117 / 48.7 | element 1 |
| 2 | 76.577 | 1.99 | 1.78560 / 39.6 | element 2 |
| 3 | -76.577 | d3 | air |  |
| 4 | 16.66 | 5.65 | 1.48849 / 70.2 | element 3 |
| 5 | -10.445 | 1.5 | 1.80100 / 35.0 | element 4 |
| 6 | -78.741 | 0.18 | air |  |
| 7 | 47.914 | 2.8 | 1.72750 / 40.3 | element 5 |
| 8 | -17.212 | d8 | air | asphere |
| 9 | -114.327 | 2.69 | 1.58547 / 29.9 | element 6, asphere |
| 10 | -27.961 | 4.14 | air | asphere |
| 11 | -10.298 | 1.4 | 1.78685 / 47.7 | element 7 |
| 12 | -135.093 | d12 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 8 | 0 | 7.0277E-05 | -5.1341E-08 | -1.0357E-09 |
| 9 | 0 | 9.6011E-05 | 1.092E-06 | 1.044E-09 |
| 10 | 0 | 2.5227E-05 | 1.3145E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.5 | mm | 0.114 | printed | lens table of Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 35 | mm | 0.14 | printed | lens table of Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 105 | mm | 0.42 | printed | lens table of Embodiment 1 in text.md |
| f_5 | focal length | position 5 | 118 | mm | 0.472 | printed | lens table of Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 7.99 | mm | 0.05 | printed | lens table of Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 14.28 | mm | 0.0571 | printed | lens table of Embodiment 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 41.22 | mm | 0.165 | printed | lens table of Embodiment 1 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 71.65 | mm | 0.287 | printed | lens table of Embodiment 1 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 82.94 | mm | 0.332 | printed | lens table of Embodiment 1 in text.md |

## Printed but not compared

- All plots. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
- The index of element 3 is printed as 1.48849. The usual glass has 1.48749, but the printed focal
  lengths follow only from 1.48849.
