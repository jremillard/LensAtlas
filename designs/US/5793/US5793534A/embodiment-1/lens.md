# Zoom lens, embodiment 1

- lens: US5793534A/embodiment-1
- source: US5793534A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 24.657 to 48.859
- f_number: 2.9 to 5.54
- half_field_deg: 42.18 to 23.98
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Samsung Aerospace Industries, Ltd. from the patent "Fast wide angle zoom lens". It
has 11 elements and 2 aspheric surfaces. The focal length is 24.657 to 48.859 mm at f/2.9 to 5.54,
with a half field of 42.18 to 23.98 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d15 | d21 |
|---|---|---|---|---|---|---|
| 1 | 24.657 | 2.9 | 42.18 | 6.9158 | 6.4594 | 6.477 |
| 2 | 48.859 | 5.54 | 23.98 | 1 | 1.1 | 31.065 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 1.5 | 1.734 / 51.05 | element 1 |
| 2 | 21.471 | 3.6 | air |  |
| 3 | 44.36 | 4.31 | 1.84666 / 23.78 | element 2 |
| 4 | -177.735 | d4 | air |  |
| 5 | infinity | 1.24 | air | stop |
| 6 | 19.399 | 6.74 | 1.56907 / 71.3 | element 3 |
| 7 | -10.661 | 0.8 | 1.81474 / 37.03 | element 4 |
| 8 | 29.196 | 0.71 | air | asphere |
| 9 | -43.933 | 1.16 | 1.7995 / 42.34 | element 5 |
| 10 | -98.728 | 0.3 | air |  |
| 11 | -39.354 | 1.75 | 1.757 / 47.71 | element 6 |
| 12 | -15.907 | 0.1 | air |  |
| 13 | 66.193 | 1 | 1.84666 / 23.78 | element 7 |
| 14 | 23.204 | 7.88 | 1.744 / 44.9 | element 8 |
| 15 | -15.849 | d15 | air | asphere |
| 16 | -41.877 | 2.5 | 1.84666 / 23.78 | element 9 |
| 17 | -20.67 | 0.1 | air |  |
| 18 | -48.546 | 1.5 | 1.835 / 42.98 | element 10 |
| 19 | 52.874 | 6.57 | air |  |
| 20 | -11.942 | 1.5 | 1.7725 / 49.62 | element 11 |
| 21 | -34.501 | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -50.6333532015 | 3.146318551797E-04 | -5.967783187191E-06 | 1.260235154036E-07 | -1.304992173681E-09 |
| 15 | 0 | 1.29862813154E-05 | -1.756483082906E-07 | 1.366696885687E-09 | -8.671899517115E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 24.657 | mm | 0.0986 | printed | Embodiment 1 in text.md |
| bf_1 | paraxial focus from the last surface | position 1 | 6.477 | mm | 0.147942 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 48.859 | mm | 0.195 | printed | Embodiment 1 in text.md |
| bf_2 | paraxial focus from the last surface | position 2 | 31.065 | mm | 0.293154 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
