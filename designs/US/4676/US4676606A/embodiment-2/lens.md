# Relay lens for a rigid endoscope, natural size

- lens: US4676606A/embodiment-2
- source: US4676606A
- example: Embodiment 2, in text.md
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

- Object at a distance of 13.5589 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -313.315 | 0.565 | 1.6968 / 55.52 |  |
| 2 | -14.584 | 0.166 | air |  |
| 3 | 11.667 | 6.221 | 1.6968 / 55.52 |  |
| 4 | -12.745 | 1.866 | 1.5927 / 35.29 |  |
| 5 | 4.391 | 5.416 | air |  |
| 6 | -3.994 | 1.985 | 1.78472 / 25.71 |  |
| 7 | -27.7571 | 6.261 | 1.6968 / 55.52 |  |
| 8 | -10.3197 | 0.814 | air |  |
| 9 | -90.1319 | 5.284 | 1.788 |  |
| 10 | -17.155 | 7.845 | air |  |
| 11 | 17.155 | 5.284 | 1.788 / 47.38 |  |
| 12 | 90.1319 | 0.814 | air |  |
| 13 | 10.3197 | 6.261 | 1.6968 / 55.52 |  |
| 14 | 27.7571 | 1.985 | 1.78472 / 25.71 |  |
| 15 | 3.994 | 5.416 | air |  |
| 16 | -4.391 | 1.866 | 1.5927 / 35.29 |  |
| 17 | 12.745 | 6.221 | 1.6968 / 55.52 |  |
| 18 | -11.667 | 0.166 | air |  |
| 19 | 14.584 | 0.565 | 1.6968 / 55.52 |  |
| 20 | 313.315 | 13.5589 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.001 | printed | text: relay at natural size |
| f_half | focal length of surfaces 11 to 20 |  | 45.03 | mm | 0.3 | printed | Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is symmetric to its middle and used at natural size. The distances to the object and the
  image are not printed; they are the two equal ones that give the magnification -1. At these
  distances the light on the axis is sharp to a few hundredths of a wavelength.
- The text says that each system carries the image over 100 mm. The lens with these distances is
  92.1 mm long. The rest is not explained in the text.
- The printed focal length f = 45.03 is that of the lenses on one side of the middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
