# Laser recording system with collimator, relay lenses and objective, 780 nm

- lens: US5471456A/embodiment-1
- source: US5471456A
- example: First embodiment, tables 1 to 5 in text.md
- type: laser recording lens system
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -54.929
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
| 9 | -17.35 | 4 | air |  |
| 10 | infinity | 6 | 1.51072 / 64.1 | beam splitter |
| 11 | infinity | 5.028 | air |  |
| 12 | 34 | 2 | 1.68468 / 53.2 | element 6 |
| 13 | -24.5 | 1.5 | 1.78565 / 25.4 | element 7 |
| 14 | -180.77 | 94.841 | air |  |
| 15 | 180.77 | 1.5 | 1.78565 / 25.4 | element 8 |
| 16 | 24.5 | 2 | 1.68468 / 53.2 | element 9 |
| 17 | -34 | 38.075 | air |  |
| 18 | infinity | 56 | 1.51072 / 64.1 | element 10 |
| 19 | infinity | 10 | air |  |
| 20 | 7.056 | 1.17 | 1.76203 / 49.6 | element 11 |
| 21 | -80.922 | 0.43 | air | rotating prism, unfolded |
| 22 | -6.667 | 0.8 | 1.82484 / 23.8 | element 12 |
| 23 | 4.194 | 1.42 | 1.76203 / 49.6 | element 13 |
| 24 | -65.76 | 0.78 | air |  |
| 25 | 16.72 | 1.22 | 1.76203 / 49.6 | element 14 |
| 26 | -8.327 | 0.05 | air |  |
| 27 | 3.3 | 1.15 | 1.76203 / 49.6 | element 15 |
| 28 | 6.818 | 1.783 | air |  |
| 29 | infinity | 1.2 | 1.51072 / 64.1 | cover plate |
| 30 | infinity | -0.0004239233 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification from laser to spot, absolute value | equal to the movement of the spot when the collimating lens moves sideways by 1 | 0.41 |  | 0.006 | printed | "tracking sensitivity" in the text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Light runs from the laser (object) through the collimating lens, a symmetrical pair of relay
  lenses and the objective to the optical tape.
- The text prints that the spot moves by 0.41 when the collimating lens moves sideways by 1, and by
  0.17 (the square) along the axis when it moves along the axis.
- Beam splitter and prism are drawn unfolded as plates.
- The table was read by an AI from the text of the patent and traced before it was taken.
