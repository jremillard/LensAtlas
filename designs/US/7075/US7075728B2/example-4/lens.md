# Zoom lens, 6 elements, 4.78 to 13.68 mm, f/2.88 to 4.92

- lens: US7075728B2/example-4
- source: US7075728B2
- example: Example 4, table 12 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.78 to 13.68
- f_number: 2.88 to 4.92
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Konica Minolta Opto, Inc. from the patent "Image-capturing lens and image- capturing
apparatus". It has 6 elements and 5 aspheric surfaces. The focal length is 4.78 to 13.68 mm at
f/2.88 to 4.92. The table gives 3 positions.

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
- Field: image heights up to 2.8.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d4 | d10 | d12 | d16 |
|---|---|---|---|---|---|---|
| 1 | 4.78 | 2.88 | 17.39 | 3.8 | 1.4 | 0.6791234 |
| 2 | 8.1 | not given | 7.13 | 6.82 | 1.6 | 0.668074 |
| 3 | 13.68 | 4.92 | 1.4 | 12.47 | 1.55 | 0.6414136 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 46.492 | 0.8 | 1.7725 / 49.6 | element 1 |
| 2 | 5.832 | 2.74 | air |  |
| 3 | 39.262 | 1.95 | 1.607 / 27 | element 2, asphere |
| 4 | -29.352 | d4 | air | asphere |
| 5 | infinity | 0.4 | air | stop |
| 6 | 7.593 | 1.6 | 1.58913 / 61.2 | element 3 |
| 7 | -20.071 | 0.2 | air |  |
| 8 | 4.138 | 1.73 | 1.497 / 56 | element 4, asphere |
| 9 | 36.672 | 0.9 | 1.607 / 27 | element 5 |
| 10 | 2.671 | d10 | air | asphere |
| 11 | 12.124 | 1.6 | 1.525 / 56 | element 6 |
| 12 | -23.122 | d12 | air | asphere |
| 13 | infinity | 1.46 | 1.5488 / 67 | plate |
| 14 | infinity | 0.4 | air |  |
| 15 | infinity | 0.5 | 1.51633 / 64.1 | plate |
| 16 | infinity | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 1.6049 | -5.6777E-05 | -4.1981E-06 | 6.8347E-07 | -1.8321E-08 | 2.9743E-10 |
| 4 | -2.7981 | -4.9966E-04 | 5.8725E-06 | -6.0808E-07 | 2.9267E-08 | -7.056E-10 |
| 8 | -0.83559 | 4.9193E-04 | -1.1968E-05 | -4.6725E-06 | 2.5498E-07 | 0 |
| 10 | -0.51743 | 1.5774E-03 | 6.1806E-05 | -3.4171E-05 | 2.2481E-06 | 0 |
| 12 | -26.74 | -2.7887E-04 | 9.5951E-06 | -2.9657E-06 | 1.8246E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.78 | mm | 0.0191 | printed | Example 4, table 12 in text.md |
| f_2 | focal length | position 2 | 8.1 | mm | 0.0324 | printed | Example 4, table 12 in text.md |
| f_3 | focal length | position 3 | 13.68 | mm | 0.0547 | printed | Example 4, table 12 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not number the stop. It is surface 5 here, and surface 5 of the patent is surface
  6.
- Examples 4 and 5 have the same lens; they differ only in how the indices of the plastics change
  with the temperature.
- The table was read by an AI from the text of the patent and traced before it was taken.
