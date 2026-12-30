# Projection zoom lens for a liquid crystal projector, 13 elements, 53.7395 to 69.82 mm, f/1.8 to 2.2

- lens: US6285509B1/example-10
- source: US6285509B1
- example: Example 10, in text.md
- type: projection lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 53.7395 to 69.82
- f_number: 1.8 to 2.2
- half_field_deg: 11.75 to 9.2
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon for a projector with liquid crystal panels, listed from the screen to the
panels. 13 elements (the glass block at the end stands for the prism that joins the three colors), 1
aspheric surface.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d15 | d22 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 53.7395 | 1.8 | 11.75 | 15.94 | 15.53 | 11.17 | 4.04 | 12.0728 |
| 2 | 62.62 | not given | not given | 6.71 | 18.5 | 7.81 | 13.66 | 12.0732 |
| 3 | 69.82 | 2.2 | 9.2 | 1.1 | 21.87 | 4.96 | 18.76 | 12.0742 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.418 | 7.7 | 1.66672 / 48.3 | element 1 |
| 2 | 618.272 | 0.2 | air |  |
| 3 | 127.652 | 3.3 | 1.49171 / 57.4 | element 2, asphere |
| 4 | 34.874 | 20.85 | air |  |
| 5 | -60.242 | 2.6 | 1.51633 / 64.1 | element 3 |
| 6 | 60.241 | 2.65 | air |  |
| 7 | 67.226 | 5.65 | 1.83400 / 37.2 | element 4 |
| 8 | 317.496 | d8 | air |  |
| 9 | 119.27 | 5.4 | 1.78590 / 44.2 | element 5 |
| 10 | -182.799 | 9.05 | air |  |
| 11 | 111.009 | 8.45 | 1.78590 / 44.2 | element 6 |
| 12 | -44.894 | 1.8 | 1.84666 / 23.8 | element 7 |
| 13 | -312.526 | d13 | air |  |
| 14 | -63.074 | 1.7 | 1.51633 / 64.1 | element 8 |
| 15 | 80.273 | d15 | air |  |
| 16 | 6902.827 | 2.3 | 1.51742 / 52.4 | element 9 |
| 17 | 145.483 | 4.4 | air |  |
| 18 | -522.549 | 14.5 | 1.72000 / 50.2 | element 10 |
| 19 | -31.435 | 2.6 | 1.80518 / 25.4 | element 11 |
| 20 | -59.588 | 0.2 | air |  |
| 21 | -2252.485 | 3.3 | 1.71300 / 53.9 | element 12 |
| 22 | -232.559 | d22 | air |  |
| 23 | 92.284 | 9.25 | 1.71300 / 53.9 | element 13 |
| 24 | -513.828 | 9.9 | air |  |
| 25 | infinity | 45 | 1.51633 / 64.1 | filter or cover plate |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 1.95682 | 5.50527E-07 | 1.9803E-11 | -3.81162E-13 | -1.30831E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 53.7395 | mm | 0.215 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 62.62 | mm | 0.2505 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 69.82 | mm | 0.2793 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The radius of surface 13, which also carries the stop, is not printed (only "(Stop)" stands
  there). It was calculated: -312.526 mm is the one value that gives the printed focal lengths and
  keeps the image in one place at all zoom positions.
- The patent prints 1.98030E-09 for A6 of surface 3. It is 1.98030E-11: with it the light spot at
  the edge of the field shrinks from about 6 mm to 0.5 mm at both ends of the zoom range.
- The patent does not print the distance of the image. The last thickness is calculated: 12.073,
  12.073, 12.074 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
