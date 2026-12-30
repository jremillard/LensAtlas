# Projection zoom lens for a liquid crystal projector, 11 elements, 48.5 to 61.98 mm, f/1.8 to 2.15

- lens: US6285509B1/example-6
- source: US6285509B1
- example: Example 6, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 48.5 to 61.98
- f_number: 1.8 to 2.15
- half_field_deg: 26.1 to 21
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a projector with liquid crystal panels, listed from the screen to the
panels. 11 elements (the glass block at the end stands for the prism that joins the three colors), 1
aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d13 | d19 | d23 |
|---|---|---|---|---|---|---|---|---|
| 1 | 48.5 | 1.8 | 26.1 | 13.04 | 17.21 | 13.52 | 1.19 | 11.0507 |
| 2 | 54.09 | not given | not given | 6.99 | 21.36 | 11.64 | 4.96 | 11.0573 |
| 3 | 61.98 | 2.15 | 21 | 0.94 | 27.09 | 7.66 | 9.26 | 11.0653 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.929 | 3 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 38.341 | 42.39 | air |  |
| 3 | -56.184 | 2.17 | 1.51633 / 64.1 | element 2 |
| 4 | 71.853 | 3.19 | air |  |
| 5 | 91.614 | 5.65 | 1.80518 / 25.4 | element 3 |
| 6 | -663.987 | d6 | air |  |
| 7 | 100.455 | 7.45 | 1.69680 / 55.5 | element 4 |
| 8 | -114.417 | 13.84 | air |  |
| 9 | 125.432 | 9.8 | 1.78590 / 44.2 | element 5 |
| 10 | -38.383 | 1.73 | 1.84666 / 23.8 | element 6 |
| 11 | 4321.736 | d11 | air |  |
| 12 | -45.896 | 1.73 | 1.48749 / 70.2 | element 7 |
| 13 | 85.746 | d13 | air |  |
| 14 | -173.697 | 8.69 | 1.69680 / 55.5 | element 8 |
| 15 | -36.426 | 2.73 | air |  |
| 16 | -35.647 | 2.6 | 1.84666 / 23.8 | element 9 |
| 17 | -56.491 | 3.64 | air |  |
| 18 | 1434.323 | 5.47 | 1.65844 / 50.9 | element 10 |
| 19 | -130.021 | d19 | air |  |
| 20 | 97.619 | 7.73 | 1.63854 / 55.4 | element 11 |
| 21 | -458.62 | 14 | air |  |
| 22 | infinity | 45 | 1.51633 / 64.2 | filter or cover plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -2.68125e-05 | 8.14595E-07 | 1.79175E-10 | -4.1837E-14 | 4.65227E-17 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 48.5 | mm | 0.194 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 54.09 | mm | 0.2164 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 61.98 | mm | 0.2479 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the image. The last thickness is calculated: 11.051,
  11.057, 11.065 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
