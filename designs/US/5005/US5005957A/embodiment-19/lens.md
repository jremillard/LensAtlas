# Rigid endoscope: objective and relay lenses, 19 elements

- lens: US5005957A/embodiment-19
- source: US5005957A
- example: Embodiment 19, in text.md
- type: endoscope with relay lenses
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: finite
- f_number: 4.966
- half_field_deg: 34.943
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope by Olympus from the cover glass to the last picture: the objective of embodiment 1
and behind it three relays of rod lenses that hand the picture on through the tube, one after the
other. Long glass rods with thin air spaces let more light through than thin lenses in a tube. All
lengths are scaled to a focal length of 1.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 8.8496 from surface 1.
- Stop: surface 7.
- Entrance pupil diameter: 0.2014.
- Half field: 34.943 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.0885 | 1.769 / 64.15 | sapphire cover glass |
| 2 | infinity | 0.059 | air |  |
| 3 | 4.8865 | 0.3835 | 1.78472 / 25.71 | element 1, asphere |
| 4 | infinity | 0.118 | 1.58144 / 40.75 | element 2 |
| 5 | 0.354 | 0.236 | air |  |
| 6 | infinity | 0.7563 | 1.8061 / 40.95 | prism that turns the view, or plane block |
| 7 | infinity | 2.0048 | 1.8061 / 40.95 | stop, element 3 |
| 8 | -1.2746 | 0.0885 | air |  |
| 9 | 2.446 | 0.885 | 1.60311 / 60.7 | element 4 |
| 10 | -0.931 | 0.295 | 1.84666 / 23.88 | element 5 |
| 11 | -4.0838 | 0.8348 | air |  |
| 12 | -0.8024 | 0.295 | 1.58144 / 40.75 | element 6 |
| 13 | infinity | 0.6785 | 1.60311 / 60.7 | element 7 |
| 14 | -1.1749 | 2.0649 | air |  |
| 15 | 5.5838 | 12.8909 | 1.62004 / 36.25 | element 8 |
| 16 | infinity | 0.7611 | air |  |
| 17 | 4.1673 | 0.295 | 1.8061 / 40.95 | element 9 |
| 18 | 1.9038 | 0.885 | 1.6516 / 58.52 | element 10 |
| 19 | -7.4569 | 0.531 | air |  |
| 20 | infinity | 12.8909 | 1.62004 / 36.25 | element 11 |
| 21 | -5.5838 | 2.3599 | air |  |
| 22 | 5.5838 | 12.8909 | 1.62004 / 36.25 | element 12 |
| 23 | infinity | 0.7611 | air |  |
| 24 | 4.1673 | 0.295 | 1.8061 / 40.95 | element 13 |
| 25 | 1.9038 | 0.885 | 1.6516 / 58.52 | element 14 |
| 26 | -7.4569 | 0.531 | air |  |
| 27 | infinity | 12.8909 | 1.62004 / 36.25 | element 15 |
| 28 | -5.5838 | 2.3599 | air |  |
| 29 | 5.5838 | 12.8909 | 1.62004 / 36.25 | element 16 |
| 30 | infinity | 0.7611 | air |  |
| 31 | 4.1673 | 0.295 | 1.8061 / 40.95 | element 17 |
| 32 | 1.9038 | 0.885 | 1.6516 / 58.52 | element 18 |
| 33 | -7.4569 | 0.531 | air |  |
| 34 | infinity | 12.8909 | 1.62004 / 36.25 | element 19 |
| 35 | -4.1673 | 1.03232 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 |
|---|---|---|---|
| 3 | 0 | 2.2613E-01 | -1.6693E-01 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_objective | focal length of the objective, surfaces 1 to 14 |  | 1 | mm | 0.004 | printed | Embodiment 19 in text.md |

## Printed but not compared

- The curves of the plots and the condition values. See [text.md](../text.md) and the PDF.

## Notes

- The table marks surface 3 as aspheric but prints no terms. The text says that this is the
  objective of embodiment 1 with a relay behind it, and all numbers of the objective are the same.
  The terms of embodiment 1 are used.
- The patent prints P = 1 + K.
- The entrance pupil diameter is the printed focal length divided by the printed F-number, both of
  the objective.
- The patent prints an image height of 0.6431.
- The table was read by an AI from the text of the patent and traced before it was taken.
