# Zoom lens, 8 elements, 5.1516 to 14.6001 mm, f/2.8363 to 4.8273

- lens: US6995922B2/embodiment-6
- source: US6995922B2
- example: Numerical data 6, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.1516 to 14.6001
- f_number: 2.8363 to 4.8273
- half_field_deg: 29 to 10.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Corporation from the patent "Zoom lens and electronic imaging apparatus
having the same". It has 8 elements with 6 aspheric surfaces. The focal length is 5.1516 to 14.6001
mm at f/2.8363 to 4.8273, with a half field of 29 to 10.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d8 | d9 | d14 | d16 | d20 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 5.15163 | 2.8363 | 29 | 1.2993 | 6.23846 | 6.70978 | 3.72065 | 1.30126 | 0.89927 |
| 2 | 8.66919 | 3.837 | 17.5 | 3.65215 | 3.88535 | 3.34865 | 7.35014 | 1.03221 | 0.89861 |
| 3 | 14.60011 | 4.8273 | 10.5 | 6.63822 | 0.8996 | 0.99969 | 10.17139 | 0.56066 | 0.8985 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -6.4061 | 7.7 | 1.68893 / 31.07 | asphere |
| 2 | infinity | 0.15 | air |  |
| 3 | 6.823 | 2.5 | 1.6935 / 53.21 | asphere |
| 4 | -75.6278 | d4 | air |  |
| 5 | -12.3367 | 0.8 | 1.7432 / 49.34 | asphere |
| 6 | 6.2521 | 0.6 | air | asphere |
| 7 | 8.9494 | 1.5 | 1.84666 / 23.78 |  |
| 8 | 48.082 | d8 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | 5.8322 | 2.2 | 1.6935 / 53.21 | asphere |
| 11 | -30.5807 | 0.15 | air | asphere |
| 12 | 6.9491 | 1.9 | 1.58913 / 61.14 |  |
| 13 | 35 | 0.6 | 1.84666 / 23.78 |  |
| 14 | 3.3853 | d14 | air |  |
| 15 | 7.5994 | 2.7 | 1.48749 / 70.23 |  |
| 16 | -15.2711 | d16 | air |  |
| 17 | infinity | 0.93 | 1.54771 / 62.84 | filter or cover glass |
| 18 | infinity | 0.7 | air |  |
| 19 | infinity | 0.7 | 1.51633 / 64.14 | filter or cover glass |
| 20 | infinity | d20 | air |  |

Materials are index / Abbe number.

| surface | K | A2 | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|---|
| 1 | 0 | 0 | 2.1326E-03 | -3.7377E-05 | 7.9883E-07 | 0 |
| 3 | 0 | 0 | -1.0134E-03 | 4.7985E-06 | -1.5827E-07 | 0 |
| 5 | 0 | 0 | 5.2064E-04 | 5.5598E-06 | -3.2808E-06 | 0 |
| 6 | 0 | 0 | -1.3075E-04 | 3.8243E-05 | -8.669E-06 | 0 |
| 10 | 0 | 0 | -3.6414E-04 | 1.0886E-05 | -1.5741E-06 | 0 |
| 11 | 0 | 0 | 4.0592E-04 | 1.8858E-05 | -1.9277E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.15163 | mm | 0.0206 | printed | zoom data of numerical data 6 in text.md |
| f_2 | focal length | position 2 | 8.66919 | mm | 0.0347 | printed | zoom data of numerical data 6 in text.md |
| f_3 | focal length | position 3 | 14.60011 | mm | 0.0584 | printed | zoom data of numerical data 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Surfaces 1 and 2 are the two faces of a prism that reflects the light once inside; the table
  unfolds the path.
- The half fields are those of tables 1 to 4 of the patent. At the widest position the outermost
  rays do not all pass with the full opening; the patent gives no edge radii.
- The table prints no glass between surfaces 19 and 20. With the glass of the other embodiments
  there (1.51633 / 64.14) the focus falls at the printed back distance (0.897 against 0.8993); with
  air it falls at 0.659. The glass is therefore given here.
- The table prints a second glass, 1.69350 / 53.21, behind surface 16, where the variable air space
  D16 is. It is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
