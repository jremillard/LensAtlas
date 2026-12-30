# Endoscope objective, 6 elements, 1 mm, f/6.051

- lens: US5005957A/embodiment-11
- source: US5005957A
- example: Embodiment 11, in text.md
- type: endoscope objective
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 6.051
- half_field_deg: 34.93
- wavelength_um: 0.5876
- reading: AI

## Description

The objective of a rigid endoscope by Olympus. It is a retrofocus lens: a strong negative lens in
front with an aspheric surface against distortion, then a long glass block that can be a prism for
looking sideways, then the positive group. The picture would be passed on through the tube by relay
lenses. All lengths are scaled to a focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 17.2612 from surface 1.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 34.93 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1726 | 1.769 / 64.15 | sapphire cover glass |
| 2 | infinity | 0.1151 | air |  |
| 3 | 2.455 | 0.2877 | 1.8061 / 40.95 | element 1, asphere |
| 4 | 0.4488 | 0.2301 | air |  |
| 5 | infinity | 0.9394 | 1.8061 / 40.95 | prism that turns the view, or plane block |
| 6 | infinity | 2.0525 | 1.8061 / 40.95 | stop, element 2 |
| 7 | -1.29 | 0.1726 | air |  |
| 8 | 3.7635 | 1.1507 | 1.60311 / 60.7 | element 3 |
| 9 | -1.0598 | 0.2301 | 1.84666 / 23.78 | element 4 |
| 10 | -1.935 | 0.4603 | air |  |
| 11 | -0.6904 | 0.3452 | 1.78472 / 25.71 | element 5 |
| 12 | infinity | 0.725 | 1.6968 / 55.52 | element 6 |
| 13 | -1.1438 | 1.396614 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.9848E-01 | 3.9318E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 11 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The thickness d11 is missing in the table. The 0.3452 used here is calculated from the printed
  focal length. The other thicknesses of this lens are multiples of 0.0575, and this is one too.
- The patent prints P = 1 + K.
- The patent prints an image height of 0.6674.
- The table was read by an AI from the text of the patent and traced before it was taken.
