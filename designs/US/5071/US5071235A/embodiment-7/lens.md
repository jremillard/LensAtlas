# Zoom lens, 4 elements, 36.09 to 49.69 mm, f/5.6 to 7.7

- lens: US5071235A/embodiment-7
- source: US5071235A
- example: Embodiment 7 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: infinity
- focal_length_mm: 36.09 to 49.69
- f_number: 5.6 to 7.7
- half_field_deg: 30.2 to 23.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Corporation from the patent "Small type variable focal length lens". It has 4
elements and 2 aspheric surfaces. The focal length is 36.09 to 49.69 mm at f/5.6 to 7.7, with a half
field of 30.2 to 23.1 degrees. The table gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 2.25 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d8 |
|---|---|---|---|---|---|
| 1 | 36.09 | 5.6 | 30.2 | 19.1 | 9.856568 |
| 2 | 49.69 | 7.7 | 23.1 | 10.9 | 28.68865 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 33.7 | 1.5 | 1.583 / 30 | element 1 |
| 2 | 10.969 | 0.6 | air | asphere |
| 3 | 7.47 | 3 | 1.492 / 57 | element 2 |
| 4 | 16.55 | 4.5 | air | asphere |
| 5 | -24.889 | 5 | 1.7725 / 49.6 | element 3 |
| 6 | -12.581 | d6 | air |  |
| 7 | -29.124 | 2.6 | 1.69895 / 30.1 | element 4 |
| 8 | 392.085 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 2 | -1.3642 | 1.6906E-05 | -1.4206E-06 |
| 4 | 10.526 | 2.662E-04 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.09 | mm | 0.144 | printed | Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 49.69 | mm | 0.199 | printed | Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Stop: the diaphragm lies in this space
- The table was read by an AI from the text of the patent and traced before it was taken.
