# Relay lens for a rigid endoscope, natural size

- lens: US4676606A/embodiment-1
- source: US4676606A
- example: Embodiment 1, in text.md
- type: relay lens
- elements: 11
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

- Object at a distance of 14.6706 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.646 | 2.753 | 1.6968 / 55.52 |  |
| 2 | -23.009 | 3.287 | air |  |
| 3 | 9.164 | 6.216 | 1.6968 / 55.52 |  |
| 4 | infinity | 1.615 | 1.71736 / 29.51 |  |
| 5 | 3.524 | 4.961 | air |  |
| 6 | -5.899 | 1.615 | 1.71736 / 29.51 |  |
| 7 | infinity | 6.222 | 1.6968 / 55.52 |  |
| 8 | -9.851 | 0.374 | air |  |
| 9 | 21.179 | 8.276 | 1.6968 / 55.52 |  |
| 10 | -21.179 | 0.374 | air |  |
| 11 | 9.851 | 6.222 | 1.6968 / 55.52 |  |
| 12 | infinity | 1.615 | 1.71736 / 29.51 |  |
| 13 | 5.899 | 4.961 | air |  |
| 14 | -3.524 | 1.615 | 1.71736 / 29.51 |  |
| 15 | infinity | 6.216 | 1.6968 / 55.52 |  |
| 16 | -9.164 | 3.287 | air |  |
| 17 | 23.009 | 2.753 | 1.6968 / 55.52 |  |
| 18 | -58.646 | 14.6706 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.001 | printed | text: relay at natural size |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is symmetric to its middle and used at natural size. The distances to the object and the
  image are not printed; they are the two equal ones that give the magnification -1. At these
  distances the light on the axis is sharp to a few hundredths of a wavelength.
- The text says that each system carries the image over 100 mm. The lens with these distances is
  91.7 mm long. The rest is not explained in the text.
- The printed focal length f = 64.674 is that of the lenses on one side of the middle, where the
  middle lens is cut in half. How that half was counted is not clear, so the value is only quoted.
- The table was read by an AI from the text of the patent and traced before it was taken.
