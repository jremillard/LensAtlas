# Endoscope relay of glass rods, 100 mm from image to image

- lens: US4693568A/embodiment-6
- source: US4693568A
- example: Embodiment 6, in text.md
- type: relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: -1
- wavelength_um: 0.5876
- reading: AI

## Description

One link of the chain that carries the picture through a stiff endoscope, by Olympus. Two long rods
of glass with curved ends stand on both sides, with two thick bent lenses in the middle. The link
turns the picture upside down at its own size, 100 mm away, and several of them stand one behind the
other. The bent lenses flatten the picture. From the patent "Image transmission optical system for
an endoscope".

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 3.25 from surface 1.
- Stop: 1.62 behind surface 5, the middle of the space.
- Aperture: not given in the text. No expected value depends on it. Use F/10 for drawings.
- Field: object heights up to 1.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.381 | 38.85 | 1.62 / 36.25 |  |
| 2 | -5.968 | 0.88 | 1.92286 / 21.29 |  |
| 3 | -13.477 | 2.27 | air |  |
| 4 | -9.7213 | 3.13 | 1.92286 / 21.29 |  |
| 5 | -9.926 | 3.24 | air |  |
| 6 | 9.926 | 3.13 | 1.92286 / 21.29 |  |
| 7 | 9.7213 | 2.27 | air |  |
| 8 | 13.477 | 0.88 | 1.92286 / 21.29 |  |
| 9 | 5.968 | 38.85 | 1.62 / 36.25 |  |
| 10 | -18.381 | 3.25 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text: symmetric system |
| f_half | focal length of surfaces 2 to 5, with the glass of the rod in front |  | 35.014 | mm | 0.21 | printed | lens table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance of the two transmitted pictures is 100 mm. That is printed; the space in front of the
  first and behind the last surface is half of what is left. The calculated picture lies there
  within 0.11 mm.
- Stop: the patent names none. The light is limited by the bent lenses. The middle of the symmetric
  system is taken.
- Aperture: the patent draws its curves for lenses of 4 mm diameter.
- Field: the transmitted picture has a diameter of 3 mm.
- The table was read by an AI from the text of the patent and traced before it was taken.
