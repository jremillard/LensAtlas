# Zoom lens, 12 elements, 1 to 7.6 mm, f/1.65 to 2.43

- lens: US5341243A/example-3
- source: US5341243A
- example: Example 3 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 7.6
- f_number: 1.65 to 2.43
- half_field_deg: 24.4 to 3.4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 12
elements and 1 aspheric surface. The focal length is 1 to 7.6 mm at f/1.65 to 2.43, with a half
field of 24.4 to 3.4 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.65 | 24.4 | 0.18 | 2.8 | 0.97 | 1.217876 |
| 2 | 4.4 | not given | not given | 2.21 | 0.78 | 0.44 | 1.743212 |
| 3 | 7.6 | 2.43 | 3.4 | 2.78 | 0.21 | 0.97 | 1.210465 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 7.446 | 0.138 | 1.80518 / 25.4 | element 1 |
| 2 | 3.672 | 0.574 | 1.51633 / 64.1 | element 2 |
| 3 | -13.78 | 0.037 | air |  |
| 4 | 3.219 | 0.416 | 1.60311 / 60.7 | element 3 |
| 5 | 11.755 | d5 | air |  |
| 6 | 4.976 | 0.111 | 1.6968 / 55.5 | element 4 |
| 7 | 1.101 | 0.423 | air |  |
| 8 | -1.492 | 0.111 | 1.6968 / 55.5 | element 5 |
| 9 | 1.442 | 0.259 | 1.84666 / 23.9 | element 6 |
| 10 | 129.653 | d10 | air |  |
| 11 | infinity | 0.2 | air | stop |
| 12 | 2.25 | 0.463 | 1.60311 / 60.7 | element 7, asphere |
| 13 | -3.189 | 0.064 | air |  |
| 14 | -2.292 | 0.111 | 1.80518 / 25.4 | element 8 |
| 15 | -6.099 | d15 | air |  |
| 16 | 4.707 | 0.12 | 1.84666 / 23.9 | element 9 |
| 17 | 2.436 | 0.168 | air |  |
| 18 | 17602.765 | 0.287 | 1.60311 / 60.7 | element 10 |
| 19 | -2.688 | 0.027 | air |  |
| 20 | 2.698 | 0.351 | 1.51633 / 64.1 | element 11 |
| 21 | -5.82 | 0.74 | air |  |
| 22 | infinity | 0.74 | 1.51633 / 64.1 | element 12 |
| 23 | infinity | d23 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 12 | 0 | -1.715E-02 | 3.506E-03 | 3.715E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 4.4 | mm | 0.0176 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 7.6 | mm | 0.0304 | printed | Example 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
