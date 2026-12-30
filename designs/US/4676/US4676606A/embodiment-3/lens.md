# Relay lens for a rigid endoscope, natural size

- lens: US4676606A/embodiment-3
- source: US4676606A
- example: Embodiment 3, in text.md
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

- Object at a distance of 4.9803 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -16.589 | 3.733 | 1.6968 / 55.52 |  |
| 2 | -12.559 | 5.447 | air |  |
| 3 | 8.1 | 5.632 | 1.6968 / 55.52 |  |
| 4 | infinity | 1.864 | 1.71736 / 29.51 |  |
| 5 | 5.4674 | 9.899 | air |  |
| 6 | -3.474 | 1.864 | 1.71736 / 29.51 |  |
| 7 | infinity | 5.632 | 1.6968 / 55.52 |  |
| 8 | -8.1 | 0.498 | air |  |
| 9 | -238.045 | 2.987 | 1.6968 / 55.52 |  |
| 10 | -19.919 | 7.466 | air |  |
| 11 | 19.919 | 2.987 | 1.6968 / 55.52 |  |
| 12 | 238.045 | 0.498 | air |  |
| 13 | 8.1 | 5.632 | 1.6968 / 55.52 |  |
| 14 | infinity | 1.864 | 1.71736 / 29.51 |  |
| 15 | 3.474 | 9.899 | air |  |
| 16 | -5.4674 | 1.864 | 1.71736 / 29.51 |  |
| 17 | infinity | 5.632 | 1.6968 / 55.52 |  |
| 18 | -8.1 | 5.447 | air |  |
| 19 | 12.559 | 3.733 | 1.6968 / 55.52 |  |
| 20 | 16.589 | 4.9803 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.001 | printed | text: relay at natural size |
| f_half | focal length of surfaces 11 to 20 |  | 52.254 | mm | 0.3 | printed | Embodiment 3 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is symmetric to its middle and used at natural size. The distances to the object and the
  image are not printed; they are the two equal ones that give the magnification -1. At these
  distances the light on the axis is sharp to a few hundredths of a wavelength.
- The text says that each system carries the image over 100 mm. The lens with these distances is
  92.5 mm long. The rest is not explained in the text.
- The printed focal length f = 52.254 is that of the lenses on one side of the middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
