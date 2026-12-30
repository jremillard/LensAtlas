# Zoom lens, 3 elements, 36.18 to 67.7 mm, f/4.63 to 8.77

- lens: US5274504A/example-4
- source: US5274504A
- example: Numerical Example 4 in text.md
- type: zoom lens
- elements: 3
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.18 to 67.7
- f_number: 4.63 to 8.77
- half_field_deg: 30.8 to 17.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 3 elements and 3 aspheric
surfaces. The focal length is 36.18 to 67.7 mm at f/4.63 to 8.77, with a half field of 30.8 to 17.7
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

| position | focal length | F-number | half field (deg) | d2 | d5 | d6 | d8 |
|---|---|---|---|---|---|---|---|
| 1 | 36.18 | 4.63 | 30.8 | 3.26 | 1 | 26.77 | 4.529188 |
| 2 | 52.04 | not given | not given | 3.68 | 5.01 | 14.35 | 21.64813 |
| 3 | 67.7 | 8.77 | 17.7 | 3.94 | 4.88 | 10.08 | 38.60179 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 21.95 | 1.8 | 1.78472 / 25.7 | element 1, asphere |
| 2 | 14.89 | d2 | air |  |
| 3 | infinity | 1 | air | stop |
| 4 | 858.91 | 4 | 1.48749 / 70.2 | element 2 |
| 5 | -10.96 | d5 | air | asphere |
| 6 | infinity | d6 | air |  |
| 7 | -14.44 | 1.7 | 1.71299 / 53.8 | element 3, asphere |
| 8 | -41.43 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -1.21E-04 | -6.97E-07 | -2.46E-08 | 0 |
| 5 | 0 | -4.4E-05 | -4.84E-07 | 3.85E-08 | -1.21E-09 |
| 7 | 0 | 1.5E-06 | 4.47E-08 | 6.82E-10 | 3.67E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.18 | mm | 0.145 | printed | Numerical Example 4 in text.md |
| f_2 | focal length | position 2 | 52.04 | mm | 0.208 | printed | Numerical Example 4 in text.md |
| f_3 | focal length | position 3 | 67.7 | mm | 0.271 | printed | Numerical Example 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints the F-number and the field only for the two ends, and no image distance.
- Surface 6 is a flare stop: a plane with no glass.
- The table was read by an AI from the text of the patent and traced before it was taken.
