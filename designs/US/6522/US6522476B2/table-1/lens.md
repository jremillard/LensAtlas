# Zoom lens, 9 elements, 5.4 to 16 mm, f/2.5 to 4.2

- lens: US6522476B2/table-1
- source: US6522476B2
- example: Table 1 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.4 to 16
- f_number: 2.5 to 4.2
- half_field_deg: 32.7 to 11.7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Pentax Corporation from the patent "Three-group zoom lens". It has 9 elements and 2
aspheric surfaces. The focal length is 5.4 to 16 mm at f/2.5 to 4.2, with a half field of 32.7 to
11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d16 | d18 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 5.4 | 2.5 | 32.7 | 19.792 | 2.469 | 3.687 | -0.001864357 |
| 2 | 10.8 | 3.4 | 17.1 | 6.504 | 7.577 | 3.687 | -0.002240935 |
| 3 | 16 | 4.2 | 11.7 | 2.186 | 12.497 | 3.687 | -0.004294554 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 43.222 | 2.76 | 1.58913 / 61.2 | element 1 |
| 2 | -131.211 | 0.2 | air |  |
| 3 | 39.383 | 1 | 1.83481 / 42.7 | element 2 |
| 4 | 10.511 | 2.23 | air |  |
| 5 | 739.767 | 1 | 1.804 / 46.6 | element 3 |
| 6 | 8.734 | 1.7 | air |  |
| 7 | 11.244 | 2.16 | 1.80518 / 25.4 | element 4 |
| 8 | 43.222 | d8 | air |  |
| 9 | infinity | 0.7 | air | stop |
| 10 | 13.083 | 1.92 | 1.6968 / 55.5 | element 5 |
| 11 | -334.168 | 0.5 | air |  |
| 12 | 6.122 | 1.72 | 1.65844 / 50.9 | element 6 |
| 13 | 63.558 | 2.38 | 1.80518 / 25.4 | element 7 |
| 14 | 4.871 | 0.55 | air |  |
| 15 | 15.842 | 2.26 | 1.58913 / 61.2 | element 8, asphere |
| 16 | -97.797 | d16 | air |  |
| 17 | 30.292 | 1.8 | 1.6935 / 53.2 | element 9, asphere |
| 18 | -63.729 | d18 | air |  |
| 19 | infinity | 1.8 | 1.51633 / 64.1 | plane plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 15 | 0 | -6.57E-04 | -4.6E-05 |
| 17 | 0 | 3.23E-05 | 1.22E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.4 | mm | 0.0216 | printed | Table 1 in text.md |
| f_2 | focal length | position 2 | 10.8 | mm | 0.0432 | printed | Table 1 in text.md |
| f_3 | focal length | position 3 | 16 | mm | 0.064 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The space of 3.687 before the plane plate is for an object at infinity. The patent also prints the
  spaces for near objects (Table 4).
- The table was read by an AI from the text of the patent and traced before it was taken.
