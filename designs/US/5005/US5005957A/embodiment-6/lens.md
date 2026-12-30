# Endoscope objective, 7 elements, 1 mm, f/5.2

- lens: US5005957A/embodiment-6
- source: US5005957A
- example: Embodiment 6, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.2
- half_field_deg: 33.495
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

- Object at a distance of 8.3426 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 33.495 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0834 | 1.769 / 64.15 | sapphire cover glass |
| 2 | infinity | 0.0556 | air |  |
| 3 | 4.6851 | 0.3615 | 1.78472 / 25.71 | element 1, asphere |
| 4 | infinity | 0.1112 | 1.58144 / 40.75 | element 2 |
| 5 | 0.3337 | 0.2225 | air |  |
| 6 | infinity | 0.7131 | 1.8061 / 40.95 | prism that turns the view, or plane block |
| 7 | infinity | 1.8898 | 1.8061 / 40.95 | stop, element 3 |
| 8 | -1.2954 | 0.0834 | air |  |
| 9 | 1.7066 | 0.8343 | 1.60311 / 60.7 | element 4 |
| 10 | -0.9557 | 0.2781 | 1.84666 / 23.88 | element 5 |
| 11 | -7.5841 | 0.8089 | air |  |
| 12 | -0.6839 | 0.2781 | 1.58144 / 40.75 | element 6 |
| 13 | infinity | 0.6396 | 1.60311 / 60.7 | element 7 |
| 14 | -1.034 | 0.8261497 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.0085E-01 | -2.242E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 6 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints P = 1 + K.
- The patent prints an image height of 0.6062.
- The table was read by an AI from the text of the patent and traced before it was taken.
