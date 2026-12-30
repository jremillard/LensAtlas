# Zoom lens, 6 elements, 36.051 to 67.881 mm, f/4.3 to 8.1

- lens: US5617254A/embodiment-5
- source: US5617254A
- example: Embodiment 5 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.051 to 67.881
- f_number: 4.3 to 8.1
- half_field_deg: 30.2 to 17.6
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Compact zoom lens". It has 6 elements and 3
aspheric surfaces. The focal length is 36.051 to 67.881 mm at f/4.3 to 8.1, with a half field of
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
| 1 | 36.051 | 4.3 | 30.2 | 7.947 | 11.70016 |
| 2 | 49.471 | not given | not given | 4.333 | 24.25653 |
| 3 | 67.881 | 8.1 | 17.6 | 1.7 | 41.48152 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 9.842 | 2.05 | 1.48749 / 70.44 | element 1 |
| 2 | 16.064 | 1.39 | air |  |
| 3 | -14.639 | 1 | 1.8061 / 33.27 | element 2 |
| 4 | -98.553 | 0.8 | air |  |
| 5 | -89.712 | 1.56 | 1.48749 / 70.44 | element 3 |
| 6 | -25.735 | 0.5 | air |  |
| 7 | 36.247 | 2.39 | 1.51823 / 58.96 | element 4, asphere |
| 8 | -13.007 | 0.5 | air |  |
| 9 | infinity | d9 | air | stop |
| 10 | -37.397 | 1.78 | 1.80518 / 25.46 | element 5, asphere |
| 11 | -25.834 | 4.32 | air | asphere |
| 12 | -8.753 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | -30.326 | d13 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -12.83811 | -1.23337E-04 | 6.13818E-07 | -1.07798E-07 | 2.66752E-09 |
| 10 | -10.46612 | 9.85754E-05 | -2.59363E-06 | 1.39722E-07 | -9.37474E-10 |
| 11 | -4.46342 | 8.84954E-06 | -1.91889E-06 | 6.06607E-08 | 1.04825E-10 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.051 | mm | 0.144 | printed | Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 49.471 | mm | 0.198 | printed | Embodiment 5 in text.md |
| f_3 | focal length | position 3 | 67.881 | mm | 0.272 | printed | Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The diaphragm stands 0.50 mm behind the first group.
- The patent also prints the focal length of the first group over the shortest focal length, 0.628;
  the table gives the same.
- In the text the index 1.80518 / 25.46 stands in the line of the diaphragm. It belongs to the space
  behind surface 10.
- The table was read by an AI from the text of the patent and traced before it was taken.
