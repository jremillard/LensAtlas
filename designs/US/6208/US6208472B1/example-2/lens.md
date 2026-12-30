# Zoom lens, 7 elements, 3.75003 to 11.1 mm, f/2.8

- lens: US6208472B1/example-2
- source: US6208472B1
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.75003 to 11.1
- f_number: 2.8
- half_field_deg: 31.8
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Lens drive control device and image pickup
apparatus having the same". It has 7 elements and 2 aspheric surfaces. The focal length is 3.75003
to 11.1 mm at f/2.8, with a half field of 31.8 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d11 | d15 |
|---|---|---|---|---|---|---|
| 1 | 3.75003 | 2.8 | 31.8 | 11.85 | 1.12 | 0.8910243 |
| 2 | 8.6 | not given | not given | 2.69 | 9.04 | 0.8949273 |
| 3 | 11.1 | not given | not given | 1.1 | 13.12 | 0.8929535 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.17 | 1 | 1.7433 / 49.2 | element 1 |
| 2 | 3.472 | 2.78 | air | asphere |
| 3 | 8.363 | 4.13 | 1.84666 / 23.8 | element 2 |
| 4 | 17.062 | d4 | air |  |
| 5 | infinity | 1.1 | air | stop |
| 6 | 6.211 | 4.78 | 1.6968 / 55.5 | element 3 |
| 7 | -10.395 | 0.31 | air |  |
| 8 | -6.817 | 2 | 1.84666 / 23.8 | element 4 |
| 9 | -2163.195 | 1.2 | air |  |
| 10 | 10.043 | 1.6 | 1.73077 / 40.6 | element 5 |
| 11 | 21.256 | d11 | air | asphere |
| 12 | 154.453 | 1 | 1.804 / 46.6 | element 6 |
| 13 | -23.948 | 3.1 | air |  |
| 14 | infinity | 3.1 | 1.51633 / 64.2 | element 7 |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1.52122 | 2.11152E-03 | -1.34125E-05 |
| 11 | 64.9763 | 3.59566E-04 | -5.3652E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.75003 | mm | 0.015 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 8.6 | mm | 0.0344 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 11.1 | mm | 0.0444 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- F/2.8 and the half field are printed for the shortest focal length.
- The table was read by an AI from the text of the patent and traced before it was taken.
