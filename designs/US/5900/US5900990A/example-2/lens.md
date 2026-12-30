# Zoom lens, 4 elements, 36.35 to 67.43 mm, f/3.62 to 6.72

- lens: US5900990A/example-2
- source: US5900990A
- example: Table 2 in text.md
- type: zoom lens
- elements: 4
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.35 to 67.43
- f_number: 3.62 to 6.72
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens of only four single lenses for compact cameras by Minolta, from the patent "Zoom lens
system". It has a positive front group and a negative rear group, which come closer to each other
for the long focal lengths.. One lens is made of plastic.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given in the table. Use surface 4. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d8 |
|---|---|---|---|---|
| 1 | 36.35 | 3.62 | 12.341 | 9.960683 |
| 2 | 49.28 | 4.91 | 7.595 | 22.73574 |
| 3 | 67.43 | 6.72 | 4 | 40.68525 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.492 | 2.45 | 1.92248 / 20.88 | element 1, asphere |
| 2 | 16.99 | 3.75 | air | asphere |
| 3 | 92.77 | 3.8 | 1.58913 / 61.11 | element 2 |
| 4 | -12.982 | d4 | air |  |
| 5 | -37.898 | 3.35 | 1.5251 / 56.38 | element 3, asphere |
| 6 | -22.588 | 4.45 | air |  |
| 7 | -10.35 | 1 | 1.6968 / 56.47 | element 4 |
| 8 | -41.659 | d8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | A11 | A12 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 0 | -2.5405213E-04 | 0 | -1.2624317E-06 | 0 | -1.8462206E-09 | 0 | 3.4377056E-11 | 0 | 0 |
| 2 | 0 | 0 | -2.3195853E-04 | 0 | -7.2322378E-07 | 0 | 1.0437014E-08 | 0 | 7.6243109E-11 | 0 | 0 |
| 5 | 0 | 2.9258116E-05 | 4.8758947E-05 | 2.4770911E-06 | -1.0222139E-07 | -4.4579524E-08 | 2.8561957E-08 | -2.1649707E-09 | -1.4381362E-11 | -1.6882466E-12 | 6.9523861E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.35 | mm | 0.145 | printed | Table 2 in text.md |
| f_2 | focal length | position 2 | 49.28 | mm | 0.197 | printed | Table 2 in text.md |
| f_3 | focal length | position 3 | 67.43 | mm | 0.27 | printed | Table 2 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The aspheric terms go up to the 16th power and some of them are odd: z has terms in r^3, r^5 and
  so on.
- The table was read by an AI from the text of the patent and traced before it was taken.
