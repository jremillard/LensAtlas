# Slender rigid endoscope with few lenses, objective and relays, field 70 degrees

- lens: US5632718A/embodiment-7
- source: US5632718A
- example: Embodiment 7, in text.md
- type: endoscope
- elements: 8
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
- Stop: surface 6.
- Numerical aperture at the object 0.00553.
- Half field: 35 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.51633 / 64.15 |  |
| 2 | 14.4251 | 0.6 | air |  |
| 3 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 4 | 4.3308 | 69.9342 | air |  |
| 5 | 44.5266 | 1.5 | 1.51633 / 64.15 |  |
| 6 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 7 | -44.5266 | 92.6837 | air |  |
| 8 | 46.8089 | 3 | 1.51633 / 64.15 |  |
| 9 | -46.8089 | 7 | air |  |
| 10 | infinity | 78.3941 | air | plane of an image |
| 11 | 64.2273 | 3 | 1.58913 / 61.18 |  |
| 12 | -10.9857 | 1 | 1.76182 / 26.55 |  |
| 13 | -24.1056 | 79.7881 | air |  |
| 14 | infinity | 20.1825 | air | plane of an image |
| 15 | 21.8483 | 3 | 1.51633 / 64.15 |  |
| 16 | -21.8483 | -981.7859 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 9 to intermediate image 1 |  | 7 | mm | 0.021 | printed | Embodiment 7 (d_9) |
| image_distance_2 | distance from surface 13 to intermediate image 2 |  | 79.7881 | mm | 0.239 | printed | Embodiment 7 (d_13) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/19.21 at the camera and the
  magnification; the camera lens is that of embodiment 5.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
