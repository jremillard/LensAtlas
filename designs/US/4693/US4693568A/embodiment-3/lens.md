# Endoscope relay of glass rods, 100 mm from image to image

- lens: US4693568A/embodiment-3
- source: US4693568A
- example: Embodiment 3, in text.md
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

- Object at a distance of 3.415 from surface 1.
- Stop: 1.135 behind surface 5, the middle of the space.
- Aperture: not given in the text. No expected value depends on it. Use F/10 for drawings.
- Field: object heights up to 1.5.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.544 | 33.36 | 1.51633 / 64.15 |  |
| 2 | -9.122 | 3.03 | air |  |
| 3 | -5.48 | 5.69 | 1.56732 / 42.83 |  |
| 4 | infinity | 3.37 | 1.51633 / 64.15 |  |
| 5 | -9.121 | 2.27 | air |  |
| 6 | 9.121 | 3.37 | 1.51633 / 64.15 |  |
| 7 | infinity | 5.69 | 1.56732 / 42.83 |  |
| 8 | 5.48 | 3.03 | air |  |
| 9 | 9.122 | 33.36 | 1.51633 / 64.15 |  |
| 10 | -17.544 | 3.415 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | -1 |  | 0.004 | printed | text: symmetric system |
| f_half | focal length of surfaces 2 to 5, with the glass of the rod in front |  | 36.498 | mm | 0.219 | printed | lens table |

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
