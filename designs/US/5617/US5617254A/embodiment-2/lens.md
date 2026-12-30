# Zoom lens, 6 elements, 36.065 to 67.95 mm, f/4.5 to 8.5

- lens: US5617254A/embodiment-2
- source: US5617254A
- example: Embodiment 2 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.065 to 67.95
- f_number: 4.5 to 8.5
- half_field_deg: 30.2 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 6 elements and 2
aspheric surfaces. The focal length is 36.065 to 67.95 mm at f/4.5 to 8.5, with a half field of 30.2
to 17.6 degrees. The table gives 3 positions.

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
| 1 | 36.065 | 4.5 | 30.2 | 10.308 | 11.40889 |
| 2 | 49.504 | not given | not given | 5.666 | 25.35733 |
| 3 | 67.95 | 8.5 | 17.6 | 2.284 | 44.50386 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 11.58 | 1.82 | 1.53172 / 48.84 | element 1 |
| 2 | 19.642 | 1.37 | air |  |
| 3 | -12.337 | 1.69 | 1.8061 / 33.27 | element 2 |
| 4 | -54.331 | 0.35 | air |  |
| 5 | -25.437 | 1.73 | 1.48749 / 70.44 | element 3 |
| 6 | -12.596 | 0.1 | air |  |
| 7 | 51.698 | 2.31 | 1.5168 / 64.2 | element 4, asphere |
| 8 | -14.64 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -25.013 | 1.96 | 1.80518 / 25.46 | element 5, asphere |
| 11 | -18.525 | 4.39 | air |  |
| 12 | -10.284 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | -41.493 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | 6.49367 | -9.42612E-05 | -6.47699E-07 | 2.38169E-08 | -5.99239E-10 |
| 10 | 3.06249 | 6.50446E-05 | 3.85475E-07 | 2.9981E-09 | -5.5204E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.065 | mm | 0.144 | printed | Embodiment 2 in text.md |
| f_2 | focal length | position 2 | 49.504 | mm | 0.198 | printed | Embodiment 2 in text.md |
| f_3 | focal length | position 3 | 67.95 | mm | 0.272 | printed | Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands 0.50 mm behind the first group.
- The patent also prints the focal length of the first group over the shortest focal length, 0.676;
  the table gives the same.
- The space d9 at the long setting is printed as 2.248. Used here: 2.284 (two digits exchanged).
  Then the focal length is 67.950 mm as printed, instead of 68.22 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
