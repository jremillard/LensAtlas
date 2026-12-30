# Zoom lens, 3 elements, 35.18 to 67.97 mm, f/5.8 to 11.2

- lens: US5087988A/example-2
- source: US5087988A
- example: Numerical Example 2 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35.18 to 67.97
- f_number: 5.8 to 11.2
- half_field_deg: 31.5 to 17.5
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 3 elements and 1 aspheric
surface. The focal length is 35.18 to 67.97 mm at f/5.8 to 11.2, with a half field of 31.5 to 17.5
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

| position | focal length | F-number | half field (deg) | d2 | d5 | d7 |
|---|---|---|---|---|---|---|
| 1 | 35.18 | 5.8 | 31.5 | 1.08 | 25.86 | 5.88064 |
| 2 | 51.91 | not given | not given | 2.22 | 12.26 | 30.23975 |
| 3 | 67.97 | 11.2 | 17.5 | 6.68 | 3.78 | 49.51573 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.27 | 1.52 | 1.43875 / 95 | element 1 |
| 2 | -96.37 | d2 | air |  |
| 3 | infinity | 0.88 | air | stop |
| 4 | -9.23 | 5.2 | 1.53172 / 48.9 | element 2 |
| 5 | -8.96 | d5 | air | asphere |
| 6 | -35.48 | 1.1 | 1.63636 / 35.4 | element 3 |
| 7 | 187.27 | d7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | 9.001E-05 | 9.613E-07 | 5.415E-22 | 9.366E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35.18 | mm | 0.141 | printed | Numerical Example 2 in text.md |
| f_2 | focal length | position 2 | 51.91 | mm | 0.208 | printed | Numerical Example 2 in text.md |
| f_3 | focal length | position 3 | 67.97 | mm | 0.272 | printed | Numerical Example 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number and the field only for the two ends, and no image distance.
- The iris stands in front of the second group and moves with it.
- The table was read by an AI from the text of the patent and traced before it was taken.
