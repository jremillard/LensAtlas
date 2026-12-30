# Relay lens for a rigid endoscope, natural size

- lens: US4676606A/embodiment-5
- source: US4676606A
- example: Embodiment 5, in text.md
- type: relay lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

Carries the image through the tube of a rigid endoscope. Thick meniscus lenses face each other so
that the field curves the other way than in usual relays and balances their error. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 9.4556 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 3.843 | 1.6968 / 55.52 |  |
| 2 | -11.657 | 0.511 | air |  |
| 3 | 19.494 | 4.611 | 1.6968 / 55.52 |  |
| 4 | -23.2315 | 1.281 | 1.5927 / 35.29 |  |
| 5 | 5.245 | 7.711 | air |  |
| 6 | -5.987 | 1.383 | 1.78472 / 25.71 |  |
| 7 | -27.5298 | 4.918 | 1.6968 / 55.52 |  |
| 8 | -10.0528 | 2.586 | air |  |
| 9 | 66.31 | 3.459 | 1.788 / 47.38 |  |
| 10 | -33.906 | 10.256 | air |  |
| 11 | 33.906 | 3.459 | 1.788 / 47.38 |  |
| 12 | -66.31 | 2.586 | air |  |
| 13 | 10.0528 | 4.918 | 1.6968 / 55.52 |  |
| 14 | 27.5298 | 1.383 | 1.78472 / 25.71 |  |
| 15 | 5.987 | 7.711 | air |  |
| 16 | -5.245 | 1.281 | 1.5927 / 35.29 |  |
| 17 | 23.2315 | 4.611 | 1.6968 / 55.52 |  |
| 18 | -19.494 | 0.511 | air |  |
| 19 | 11.657 | 3.843 | 1.6968 / 55.52 |  |
| 20 | infinity | 9.4556 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.001 | printed | text: relay at natural size |
| f_half | focal length of surfaces 11 to 20 |  | 38.618 | mm | 0.3 | printed | Embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is symmetric to its middle and used at natural size. The distances to the object and the
  image are not printed; they are the two equal ones that give the magnification -1. At these
  distances the light on the axis is sharp to a few hundredths of a wavelength.
- The text says that each system carries the image over 100 mm. The lens with these distances is
  89.8 mm long. The rest is not explained in the text.
- The printed focal length f = 38.618 is that of the lenses on one side of the middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
