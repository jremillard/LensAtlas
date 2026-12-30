# Endoscope objective with zoom, 6 elements, 1.07 to 1.7 mm, f/7.2 to 11.4

- lens: US6252723B1/embodiment-5
- source: US6252723B1
- example: Embodiment 5, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 1.07 to 1.7
- f_number: 7.2 to 11.4
- half_field_deg: 56.75 to 16.45
- wavelength_um: 0.5876
- reading: AI

## Description

A front lens by Olympus for an endoscope that zooms and focuses on near tissue at the same time. 6
elements, 1 aspheric surface. The plates are laser and color filters and the cover glass of the
sensor.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the last thickness is calculated, the paraxial image of the object.

| position | focal length | object distance | F-number | half field (deg) | d6 | d9 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 1.07 | 9 | 7.2 | 56.75 | 0.2 | 1.30746 | -0.0323 |
| 2 | 1.7 | 2 | 11.4 | 16.45 | 1.20746 | 0.3 | 0.0883 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.3 | 1.88300 / 40.78 | element 1 |
| 2 | 0.5012 | 0.6125 | air |  |
| 3 | infinity | 0.9539 | 1.61800 / 63.33 | element 2 |
| 4 | -1.1459 | 0.05 | air |  |
| 5 | 2.6528 | 0.5 | 1.51633 / 64.14 | element 3 |
| 6 | -2.7819 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | -2.4333 | 0.3 | 1.88300 / 40.76 | element 4 |
| 9 | 1.6593 | d9 | air |  |
| 10 | 1.2526 | 0.7 | 1.88300 / 40.76 | element 5, asphere |
| 11 | -2.1707 | 0.1757 | air |  |
| 12 | -1.6001 | 0.2995 | 1.84666 / 23.78 | element 6 |
| 13 | 3.576 | 0.2 | air |  |
| 14 | infinity | 0.62 | 1.51400 / 75.00 | filter or cover plate |
| 15 | infinity | 0.03 | air |  |
| 16 | infinity | 0.4 | 1.52287 / 59.89 | filter or cover plate |
| 17 | infinity | 1.1229 | air |  |
| 18 | infinity | 1.2 | 1.51633 / 64.14 | filter or cover plate |
| 19 | infinity | 0.5 | 1.51633 / 64.14 | filter or cover plate |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 10 | 0 | -8.6636E-02 | -3.4303E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1.07 | mm | 0.0075 | printed | lens table of Embodiment 5 in text.md |
| f_2 | focal length | position 2 | 1.7 | mm | 0.0119 | printed | lens table of Embodiment 5 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The sensor lies on the last surface. The calculated image is -0.032 and 0.088 mm behind it at the
  two positions. The patent gives an image height of 0.8 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
