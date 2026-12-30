# Fisheye lens, 7 elements, 1.1449 mm, f/2.5448

- lens: US9874718B2/embodiment-3
- source: US9874718B2
- example: Embodiment 3, in text.md
- type: fisheye lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.1449
- f_number: 2.5448
- half_field_deg: 93.5
- wavelength_um: 0.5876
- reading: AI

## Description

A fisheye lens by Hanwha Techwin from the patent "Wide angle lens system". It has 7 elements with 3
aspheric surfaces. The focal length is 1.1449 mm at f/2.5448, with a half field of 93.5 degrees.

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
- Half field: 93.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.87809 | 0.7 | 1.910822 / 35.2500 |  |
| 2 | 7.6 | 2.12 | air |  |
| 3 | 17 | 0.7 | 1.772501 / 49.4670 | asphere |
| 4 | 5 | 2.857736 | air |  |
| 5 | 575.58595 | 1.02 | 1.8042 / 46.5025 |  |
| 6 | 3.74491 | 4.461391 | air |  |
| 7 | 17.03191 | 1.2 | 2.00272 / 19.3170 |  |
| 8 | -14.5249 | 1.241777 | air |  |
| 9 | infinity | 1.771271 | air | stop |
| 10 | 8.05 | 1.35479 | 1.496997 / 81.6084 |  |
| 11 | -3.4 | 0.7 | 1.945945 / 17.9843 |  |
| 12 | 188.45294 | 0.2 | air |  |
| 13 | 9.98058 | 1.672838 | 1.772501 / 49.4670 | asphere |
| 14 | -3.7088 | 0.837555 | air | asphere |
| 15 | infinity | 1 | 1.516798 / 64.1983 | plane plate |
| 16 | infinity | 3.162309 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 8.474848E-04 | -1.337721E-05 | 1.863518E-07 | 0 |
| 13 | 0 | -2.943764E-03 | 1.263583E-04 | 1.431216E-05 | -7.825563E-07 |
| 14 | 0 | 3.534246E-03 | -1.142404E-04 | 2.802997E-05 | 4.564808E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.1449 | mm | 0.01145 | printed | lens table in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The focal length calculated from the table is 0.9 % shorter than the printed one, and the image
  lies 0.04 mm before the printed place. The picture is sharp; no misprint was found.
- The table was read by an AI from the text of the patent and traced before it was taken.
