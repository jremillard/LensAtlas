# Zoom lens, 8 elements, 36 to 69 mm, f/4.34 to 7

- lens: US5148321A/embodiment-1
- source: US5148321A
- example: Embodiment 1 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36 to 69
- f_number: 4.34 to 7
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 8
elements and 2 aspheric surfaces. The focal length is 36 to 69 mm at f/4.34 to 7. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 4.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | d3 | d12 | d16 |
|---|---|---|---|---|---|
| 1 | 36 | 4.34 | 3.793 | 8.841 | 9.799663 |
| 2 | 50 | not given | 7.662 | 4.972 | 19.92172 |
| 3 | 69 | 7 | 10.725 | 1.908 | 33.35406 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.1622 | 1 | 1.72825 / 28.46 | element 1 |
| 2 | 9.5842 | 3.2327 | 1.51633 / 64.15 | element 2 |
| 3 | 21.3646 | d3 | air |  |
| 4 | infinity | 1.6092 | air | stop |
| 5 | -9.9972 | 0.8 | 1.834 / 37.16 | element 3 |
| 6 | -24.0435 | 0.1 | air |  |
| 7 | 10.8709 | 1 | 1.78472 / 25.71 | element 4 |
| 8 | 10.2303 | 0.6024 | air |  |
| 9 | 28.669 | 2.379 | 1.56384 / 60.69 | element 5 |
| 10 | -11.1168 | 0.15 | air | asphere |
| 11 | -22.1167 | 1.1949 | 1.78472 / 25.71 | element 6 |
| 12 | -17.0012 | d12 | air |  |
| 13 | -22.7663 | 2.5 | 1.49216 / 57.5 | element 7 |
| 14 | -26.848 | 1.5974 | air | asphere |
| 15 | -13.1638 | 1.7 | 1.51633 / 64.15 | element 8 |
| 16 | 149.9658 | d16 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 10 | 0 | 1.6073E-04 | -2.4044E-06 | 2.6479E-07 | -8.8591E-09 |
| 14 | 0 | -8.5285E-05 | -8.3127E-08 | -1.3005E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36 | mm | 0.144 | printed | Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 69 | mm | 0.276 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- A, B, C and D are the aspheric terms of 4th, 6th, 8th and 10th order.
- The table was read by an AI from the text of the patent and traced before it was taken.
