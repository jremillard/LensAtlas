# Zoom lens, embodiment 4

- lens: US5751496A/embodiment-4
- source: US5751496A
- example: Embodiment 4 in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 10
- f_number: 1.85 to 2.69
- half_field_deg: 28.6 to 3.1
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens of rear focus type". It has 10
elements and 3 aspheric surfaces. The focal length is 1 to 10 mm at f/1.85 to 2.69, with a half
field of 28.6 to 3.1 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.85 | 28.6 | 0.14 | 2.42 | 0.77 | 0.16 | 0.5127953 |
| 2 | 3.16 | not given | not given | 1.6 | 0.95 | 0.46 | 0.46 | 0.5342148 |
| 3 | 10 | 2.69 | 3.1 | 2.47 | 0.09 | 0.77 | 0.16 | 0.4863483 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 26.2606 | 0.1591 | 1.92286 / 20.9 | element 1 |
| 2 | 3.2696 | 0.9773 | 1.834 / 37.2 | element 2 |
| 3 | -14.2675 | 0.0341 | air |  |
| 4 | 2.9937 | 0.5227 | 1.834 / 37.2 | element 3 |
| 5 | 7.3228 | d5 | air |  |
| 6 | 5.7988 | 0.1136 | 1.883 / 40.8 | element 4 |
| 7 | 0.9158 | 0.473 | air |  |
| 8 | -1.1341 | 0.1136 | 1.60311 / 60.7 | element 5 |
| 9 | 1.5525 | 0.3705 | 1.84666 / 23.8 | element 6 |
| 10 | -18.98 | d10 | air |  |
| 11 | 1.23083 | 0.5682 | 1.6935 / 53.2 | element 7, asphere |
| 12 | -13.9119 | 0.1136 | air |  |
| 13 | 2.2262 | 0.1136 | 1.92286 / 20.9 | element 8 |
| 14 | 1.165 | 0.3864 | air |  |
| 15 | infinity | d15 | air | stop |
| 16 | 1.21138 | 0.4977 | 1.58313 / 59.4 | element 9, asphere |
| 17 | -2.79728 | d17 | air | asphere |
| 18 | 4.4435 | 0.1136 | 1.84666 / 23.8 | element 10 |
| 19 | 1.22 | 0.3977 | air |  |
| 20 | infinity | 0.7955 | 1.51633 / 64.2 | glass block |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 11 | -0.764104 | -1.1007E-02 | -4.5284E-03 |
| 16 | -0.505242 | -8.20243E-02 | -5.114E-02 |
| 17 | -0.794558 | 6.04489E-03 | -1.97443E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.004 | printed | Embodiment 4 in text.md |
| f_2 | focal length | position 2 | 3.16 | mm | 0.0126 | printed | Embodiment 4 in text.md |
| f_3 | focal length | position 3 | 10 | mm | 0.04 | printed | Embodiment 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numbers are for a focal length of 1 at the wide-angle end.
- The table prints the glass N8 beside R14. It belongs to R13, as in the other examples; the focal
  lengths then come out as printed.
- The table was read by an AI from the text of the patent and traced before it was taken.
