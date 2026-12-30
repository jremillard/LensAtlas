# Endoscope objective, 7 elements, 1 mm, f/5.259

- lens: US5005957A/embodiment-10
- source: US5005957A
- example: Embodiment 10, in text.md
- type: endoscope objective
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 1
- f_number: 5.259
- half_field_deg: 43.995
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

- Object at a distance of 13.2509 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 43.995 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.1325 | 1.769 / 64.15 | sapphire cover glass |
| 2 | infinity | 0.0883 | air |  |
| 3 | -12.8271 | 0.5742 | 1.78472 / 25.71 | element 1, asphere |
| 4 | infinity | 0.1767 | 1.58144 / 40.75 | element 2 |
| 5 | 0.53 | 0.3534 | air |  |
| 6 | infinity | 1.1318 | 1.8061 / 40.95 | prism that turns the view, or plane block |
| 7 | infinity | 3.0025 | 1.8061 / 40.95 | stop, element 3 |
| 8 | -1.6269 | 0.1325 | air |  |
| 9 | 5.9867 | 1.3251 | 1.603 / 65.48 | element 4 |
| 10 | -1.0538 | 0.4417 | 1.84666 / 23.88 | element 5 |
| 11 | -2.8854 | 0.6843 | air |  |
| 12 | -1.4437 | 0.4417 | 1.5927 / 35.29 | element 6 |
| 13 | infinity | 1.0159 | 1.51728 / 69.56 | element 7 |
| 14 | -1.8947 | 1.312203 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 1.0389E-01 | -2.2176E-02 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.004 | printed | Embodiment 10 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints P = 1 + K.
- The patent prints an image height of 0.9629.
- The table was read by an AI from the text of the patent and traced before it was taken.
