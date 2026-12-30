# Laser recording system with collimator, relay lenses and objective, 780 nm

- lens: US5471456A/embodiment-2
- source: US5471456A
- example: Second embodiment, tables 1, 6 and 7 in text.md
- type: laser recording lens system
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -255.53
- wavelength_um: 0.78
- reading: AI

## Description

The lenses of an optical tape recorder by Asahi Kogaku Kogyo Kabushiki Kaisha: a collimating lens,
two relay lenses and an objective in a rotating head, which bring the light of a laser diode (780
nm) to a spot on the tape. The patent's title is "Optical medium recording apparatus with a
rotatable optical beam deflector".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at 780 nm, the wavelength of the laser (column n780). The Abbe number is that
  of the d line.

## System

- Object at a distance of 4.861 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/20 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -7.871 | 1.9 | 1.86888 / 40.8 | element 1 |
| 2 | -6.23 | 1.97 | air |  |
| 3 | 16.83 | 1.9 | 1.61139 / 63.4 | element 2 |
| 4 | -7.241 | 1.2 | 1.82484 / 23.8 | element 3 |
| 5 | -15.563 | 6.28 | air |  |
| 6 | 36.25 | 1.3 | 1.82484 / 23.8 | element 4 |
| 7 | 14.372 | 0.45 | air |  |
| 8 | 116.842 | 1.6 | 1.72007 / 54.7 | element 5 |
| 9 | -17.35 | 98.043 | air |  |
| 10 | 34 | 2 | 1.68468 / 53.2 | element 6 |
| 11 | -24.5 | 1.5 | 1.78565 / 25.4 | element 7 |
| 12 | -180.77 | 94.841 | air |  |
| 13 | 180.77 | 1.5 | 1.78565 / 25.4 | element 8 |
| 14 | 24.5 | 2 | 1.68468 / 53.2 | element 9 |
| 15 | -34 | 0.1 | air |  |
| 16 | 9.763 | 1.7 | 1.76203 / 49.6 | element 10 |
| 17 | -212.222 | 0.65 | air |  |
| 18 | -11.336 | 1.1 | 1.82484 / 23.8 | element 11 |
| 19 | 7.04 | 2.1 | 1.72007 / 54.7 | element 12 |
| 20 | -69.476 | 2 | air |  |
| 21 | 26.5 | 1.83 | 1.76203 / 49.6 | element 13 |
| 22 | -12.8 | 0.08 | air |  |
| 23 | 4.161 | 2 | 1.76203 / 49.6 | element 14 |
| 24 | 6.53 | 2.34 | air |  |
| 25 | infinity | 1.2 | 1.51072 / 64.1 | cover plate |
| 26 | infinity | 0.0004101312 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification from laser to spot, absolute value | equal to the movement of the spot when the collimating lens moves sideways by 1 | 0.6 |  | 0.006 | printed | "tracking sensitivity" in the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Light runs from the laser (object) through the collimating lens, a symmetrical pair of relay
  lenses and the objective to the optical tape.
- The text prints that the spot moves by 0.6 when the collimating lens moves sideways by 1, and by
  0.36 (the square) along the axis when it moves along the axis.
- The mirror in front of the objective is left out.
- The table was read by an AI from the text of the patent and traced before it was taken.
