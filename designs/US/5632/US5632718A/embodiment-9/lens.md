# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-9
- source: US5632718A
- example: Embodiment 9, in text.md
- type: endoscope
- elements: 7
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- wavelength_um: 0.5876
- reading: AI

## Description

A rigid endoscope with very few lenses in the thin tube: the objective is stretched so that its
first image lies far down the tube. By Olympus.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.00613.
- Half field: 30 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80518 / 25.43 |  |
| 2 | 5.0888 | 89.1783 | air |  |
| 3 | 46.7638 | 1.5 | 1.51633 / 64.15 |  |
| 4 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 5 | -46.7638 | 87.0248 | air |  |
| 6 | infinity | 7 | air | plane of an image |
| 7 | 44.358 | 3 | 1.51633 / 64.15 |  |
| 8 | -44.358 | 75.2496 | air |  |
| 9 | 48.045 | 3 | 1.58913 / 61.18 |  |
| 10 | -10.6465 | 1 | 1.76182 / 26.55 |  |
| 11 | -25.7579 | 70.7473 | air |  |
| 12 | infinity | 20.2187 | air | plane of an image |
| 13 | 21.8878 | 3 | 1.51633 / 64.15 |  |
| 14 | -21.8878 | -981.4582 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 5 to intermediate image 1 |  | 87.0248 | mm | 0.261 | printed | Embodiment 9 (d_5) |
| image_distance_2 | distance from surface 11 to intermediate image 2 |  | 70.7473 | mm | 0.212 | printed | Embodiment 9 (d_11) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/19.54 at the camera and the
  magnification; the camera lens is that of embodiment 5.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
