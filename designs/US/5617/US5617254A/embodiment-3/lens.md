# Zoom lens, 6 elements, 36.046 to 67.896 mm, f/4.5 to 8.5

- lens: US5617254A/embodiment-3
- source: US5617254A
- example: Embodiment 3 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.046 to 67.896
- f_number: 4.5 to 8.5
- half_field_deg: 30.2 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 6 elements and 2
aspheric surfaces. The focal length is 36.046 to 67.896 mm at f/4.5 to 8.5, with a half field of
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
| 1 | 36.046 | 4.5 | 30.2 | 10.749 | 11.63733 |
| 2 | 49.47 | not given | not given | 5.688 | 25.99801 |
| 3 | 67.896 | 8.5 | 17.6 | 2 | 45.7093 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.728 | 1.81 | 1.58144 / 40.89 | element 1 |
| 2 | 20.087 | 1.27 | air |  |
| 3 | -14.856 | 1.43 | 1.84666 / 23.78 | element 2 |
| 4 | -39.595 | 1.36 | air |  |
| 5 | -38.664 | 1.98 | 1.64769 / 33.84 | element 3 |
| 6 | -25.25 | 0.1 | air |  |
| 7 | 81.561 | 2.18 | 1.58913 / 61.25 | element 4, asphere |
| 8 | -15.917 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -38.512 | 2.38 | 1.62004 / 36.3 | element 5, asphere |
| 11 | -18.695 | 3.48 | air |  |
| 12 | -10.927 | 1.5 | 1.7725 / 49.62 | element 6 |
| 13 | -60.413 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 46.84957 | -7.82543E-05 | 3.07436E-07 | -4.52666E-08 | 9.44724E-10 |
| 10 | 3.37913 | 5.79062E-05 | -2.00496E-07 | 1.23959E-08 | -8.9969E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.046 | mm | 0.144 | printed | Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 49.47 | mm | 0.198 | printed | Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 67.896 | mm | 0.272 | printed | Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands 0.50 mm behind the first group.
- The patent also prints the focal length of the first group over the shortest focal length, 0.695;
  the table gives the same.
- The table was read by an AI from the text of the patent and traced before it was taken.
