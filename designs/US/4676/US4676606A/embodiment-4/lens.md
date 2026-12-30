# Relay lens for a rigid endoscope, natural size

- lens: US4676606A/embodiment-4
- source: US4676606A
- example: Embodiment 4, in text.md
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

- Object at a distance of 13.7277 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.769 | 2.271 | 1.6968 / 55.52 |  |
| 2 | -31.769 | 0.786 | air |  |
| 3 | 7.921 | 5.842 | 1.6968 / 55.52 |  |
| 4 | infinity | 1.963 | 1.7400 / 28.29 |  |
| 5 | 3.121 | 4.399 | air |  |
| 6 | -3.121 | 1.963 | 1.7400 / 28.29 |  |
| 7 | infinity | 5.691 | 1.6968 / 55.52 |  |
| 8 | -7.279 | 1.212 | air |  |
| 9 | infinity | 5.338 | 1.6968 / 55.52 |  |
| 10 | -21.91 | 6.807 | air |  |
| 11 | 21.91 | 5.338 | 1.6968 / 55.52 |  |
| 12 | infinity | 1.212 | air |  |
| 13 | 7.279 | 5.691 | 1.6968 / 55.52 |  |
| 14 | infinity | 1.963 | 1.7400 / 28.29 |  |
| 15 | 3.121 | 4.399 | air |  |
| 16 | -3.121 | 1.963 | 1.7400 / 28.29 |  |
| 17 | infinity | 5.842 | 1.6968 / 55.52 |  |
| 18 | -7.921 | 0.786 | air |  |
| 19 | 31.769 | 2.271 | 1.6968 / 55.52 |  |
| 20 | -31.769 | 13.7277 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification |  | -1 |  | 0.001 | printed | text: relay at natural size |
| f_half | focal length of surfaces 11 to 20 |  | 50.807 | mm | 0.3 | printed | Embodiment 4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The lens is symmetric to its middle and used at natural size. The distances to the object and the
  image are not printed; they are the two equal ones that give the magnification -1. At these
  distances the light on the axis is sharp to a few hundredths of a wavelength.
- The text says that each system carries the image over 100 mm. The lens with these distances is
  93.2 mm long. The rest is not explained in the text.
- The printed focal length f = 50.807 is that of the lenses on one side of the middle.
- The table was read by an AI from the text of the patent and traced before it was taken.
