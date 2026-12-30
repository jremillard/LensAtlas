# Projection zoom lens for a liquid crystal projector, 11 elements, 70.1 to 98.1 mm, f/2 to 2.4

- lens: US6285509B1/example-9
- source: US6285509B1
- example: Example 9, in text.md
- type: projection lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 70.1 to 98.1
- f_number: 2 to 2.4
- half_field_deg: 25.2 to 18.6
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
| 1 | 70.1 | 2 | 25.2 | 25.47 | 21.04 | 25.17 | 1.29 | 13.0004 |
| 2 | 81.39 | not given | not given | 13.54 | 26.12 | 23.36 | 9.95 | 13.0039 |
| 3 | 98.1 | 2.4 | 18.6 | 1.62 | 36.06 | 18.7 | 16.59 | 13.008 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 79.761 | 3.2 | 1.49171 / 57.4 | element 1, asphere |
| 2 | 40.786 | 45.08 | air |  |
| 3 | -96.749 | 3 | 1.60311 / 60.6 | element 2 |
| 4 | 118.572 | 0.91 | air |  |
| 5 | 167.569 | 5.57 | 1.84666 / 23.8 | element 3 |
| 6 | -317.929 | d6 | air |  |
| 7 | 82.176 | 10.49 | 1.77250 / 49.6 | element 4 |
| 8 | -169.256 | 0.3 | air |  |
| 9 | 123.01 | 9.8 | 1.71300 / 53.9 | element 5 |
| 10 | -96.305 | 2.4 | 1.84666 / 23.8 | element 6 |
| 11 | 168.347 | d11 | air |  |
| 12 | -77.066 | 2.4 | 1.51633 / 64.2 | element 7 |
| 13 | 94.391 | d13 | air |  |
| 14 | 1508.559 | 10.74 | 1.69680 / 55.5 | element 8 |
| 15 | -64.19 | 3.78 | air |  |
| 16 | -49.005 | 3.6 | 1.84666 / 23.8 | element 9 |
| 17 | -80.34 | 5.04 | air |  |
| 18 | -6685.012 | 7.07 | 1.60311 / 60.6 | element 10 |
| 19 | -146.005 | d19 | air |  |
| 20 | 122.415 | 8.93 | 1.60311 / 60.6 | element 11 |
| 21 | -5136.739 | 21 | air |  |
| 22 | infinity | 60 | 1.51633 / 64.2 | filter or cover plate |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0.000521225 | 5.81857E-07 | 5.79549E-11 | 3.812E-14 | 8.94808E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 70.1 | mm | 0.2804 | printed | lens table of Example 9 in text.md |
| f_2 | focal length | position 2 | 81.39 | mm | 0.3256 | printed | lens table of Example 9 in text.md |
| f_3 | focal length | position 3 | 98.1 | mm | 0.3924 | printed | lens table of Example 9 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent does not print the distance of the image. The last thickness is calculated: 13.000,
  13.004, 13.008 mm at the 3 positions. It stays the same, which supports the table.
- The F-number of the middle position is not printed.
- The half field of the middle position is not printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
