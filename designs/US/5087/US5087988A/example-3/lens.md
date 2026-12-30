# Zoom lens, 4 elements, 35.41 to 68.02 mm, f/5.8 to 9

- lens: US5087988A/example-3
- source: US5087988A
- example: Numerical Example 3 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.41 to 68.02
- f_number: 5.8 to 9
- half_field_deg: 31.5 to 17.65
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 4 elements and 1 aspheric
surface. The focal length is 35.41 to 68.02 mm at f/5.8 to 9, with a half field of 31.5 to 17.65
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 3.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d6 | d8 |
|---|---|---|---|---|---|---|
| 1 | 35.41 | 5.8 | 31.5 | 1.15 | 26.71 | 5.953858 |
| 2 | 50.69 | not given | not given | 2.69 | 11.92 | 30.88669 |
| 3 | 68.02 | 9 | 17.65 | 9.77 | 1.82 | 51.12831 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 27.46 | 2.72 | 1.497 / 81.6 | element 1 |
| 2 | -162.71 | d2 | air |  |
| 3 | infinity | 1.1 | air | stop |
| 4 | -11.27 | 2.46 | 1.64769 / 33.8 | element 2 |
| 5 | -136.16 | 3.64 | 1.71999 / 50.3 | element 3 |
| 6 | -11.65 | d6 | air | asphere |
| 7 | -30.69 | 1.1 | 1.497 / 81.6 | element 4 |
| 8 | 236.86 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 4.059E-05 | 4.255E-07 | 6.901E-18 | 1.478E-28 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.41 | mm | 0.142 | printed | Numerical Example 3 in text.md |
| f_2 | focal length | position 2 | 50.69 | mm | 0.203 | printed | Numerical Example 3 in text.md |
| f_3 | focal length | position 3 | 68.02 | mm | 0.272 | printed | Numerical Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number and the field only for the two ends, and no image distance.
- The iris stands in front of the second group and moves with it.
- The table prints a3 as "4.255D-0" with a lost digit. Read as D-07, which has the size of the other
  examples and gives a sharp focus.
- The table was read by an AI from the text of the patent and traced before it was taken.
