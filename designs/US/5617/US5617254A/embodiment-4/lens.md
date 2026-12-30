# Zoom lens, 6 elements, 36.054 to 67.897 mm, f/4.4 to 8.3

- lens: US5617254A/embodiment-4
- source: US5617254A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.054 to 67.897
- f_number: 4.4 to 8.3
- half_field_deg: 30.2 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 6 elements and 2
aspheric surfaces. The focal length is 36.054 to 67.897 mm at f/4.4 to 8.3, with a half field of
30.2 to 17.6 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d13 |
|---|---|---|---|---|---|
| 1 | 36.054 | 4.4 | 30.2 | 10.006 | 11.23605 |
| 2 | 49.476 | not given | not given | 5.435 | 24.64675 |
| 3 | 67.897 | 8.3 | 17.6 | 2.104 | 43.05089 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.972 | 1.86 | 1.51823 / 58.96 | element 1 |
| 2 | 14.091 | 1.47 | air |  |
| 3 | -13.97 | 1 | 1.84666 / 23.78 | element 2 |
| 4 | -35.184 | 1.06 | air |  |
| 5 | -24.61 | 1.35 | 1.48749 / 70.44 | element 3 |
| 6 | -21.717 | 0.1 | air |  |
| 7 | 47.874 | 2.36 | 1.54814 / 45.82 | element 4, asphere |
| 8 | -12.981 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -37.549 | 2.69 | 1.58144 / 40.89 | element 5 |
| 11 | -16.935 | 3.44 | air | asphere |
| 12 | -9.728 | 1.5 | 1.7725 / 49.62 | element 6 |
| 13 | -49.311 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 1.05871 | -1.26916E-04 | -1.65443E-06 | 6.28168E-08 | -1.25613E-09 |
| 11 | 0.62211 | -4.37016E-05 | -1.04869E-06 | 1.0689E-08 | -1.65428E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.054 | mm | 0.144 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 49.476 | mm | 0.198 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 67.897 | mm | 0.272 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands 0.50 mm behind the first group.
- The patent also prints the focal length of the first group over the shortest focal length, 0.684;
  the table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
