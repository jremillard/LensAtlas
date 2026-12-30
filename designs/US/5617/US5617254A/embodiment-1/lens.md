# Zoom lens, 6 elements, 35.959 to 67.896 mm, f/4.5 to 8.5

- lens: US5617254A/embodiment-1
- source: US5617254A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.959 to 67.896
- f_number: 4.5 to 8.5
- half_field_deg: 30.3 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 6 elements and 2
aspheric surfaces. The focal length is 35.959 to 67.896 mm at f/4.5 to 8.5, with a half field of
30.3 to 17.6 degrees. The table gives 3 positions.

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
| 1 | 35.959 | 4.5 | 30.3 | 9.773 | 11.51341 |
| 2 | 49.474 | not given | not given | 5.418 | 25.2561 |
| 3 | 67.896 | 8.5 | 17.6 | 2.274 | 43.98924 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.331 | 1.83 | 1.53172 / 48.84 | element 1 |
| 2 | 18.864 | 1.36 | air |  |
| 3 | -12.838 | 1 | 1.8061 / 33.27 | element 2 |
| 4 | -115.806 | 0.47 | air |  |
| 5 | -45.131 | 2.17 | 1.51823 / 58.96 | element 3 |
| 6 | -15.633 | 0.1 | air |  |
| 7 | 44.616 | 2.4 | 1.5168 / 64.2 | element 4, asphere |
| 8 | -13.5 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -23.332 | 1.88 | 1.80518 / 25.46 | element 5, asphere |
| 11 | -18.102 | 4.52 | air |  |
| 12 | -9.847 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | -36.272 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 0.84283 | -1.03991E-04 | 7.35304E-08 | -4.49879E-08 | 1.1155E-09 |
| 10 | 4.13513 | 8.64254E-05 | 5.31203E-07 | 5.0822E-09 | 7.46982E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.959 | mm | 0.144 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 49.474 | mm | 0.198 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 67.896 | mm | 0.272 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands 0.50 mm behind the first group.
- The patent also prints the focal length of the first group over the shortest focal length, 0.660;
  the table gives the same.
- The radius of surface 3 is printed as 12.838. Used here: -12.838, as in the other embodiments.
  Then all focal lengths and group ratios follow.
- The table was read by an AI from the text of the patent and traced before it was taken.
