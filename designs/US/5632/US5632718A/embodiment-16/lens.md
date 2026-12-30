# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-16
- source: US5632718A
- example: Embodiment 16, in text.md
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
- Stop: surface 5.
- Numerical aperture at the object 0.00921.
- Half field: 30 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80518 / 25.43 |  |
| 2 | 4.9043 | 3 | air |  |
| 3 | 34.9905 | 84.4997 | 1.51633 / 64.15 |  |
| 4 | -41.4453 | 1 | air |  |
| 5 | infinity | 1 | air |  |
| 6 | 27.6766 | 84.3592 | 1.51633 / 64.15 |  |
| 7 | -29.619 | 7 | air |  |
| 8 | infinity | 7 | air | plane of an image |
| 9 | 30.9409 | 87.2633 | 1.51633 / 64.15 |  |
| 10 | infinity | 1 | air |  |
| 11 | 36.4798 | 3 | 1.58913 / 61.18 |  |
| 12 | -10.8874 | 1 | 1.76182 / 26.55 |  |
| 13 | -24.1409 | 59.0777 | air |  |
| 14 | infinity | 20.2847 | air | plane of an image |
| 15 | 21.8841 | 3 | 1.51454 / 54.69 |  |
| 16 | -21.8841 | -978.9856 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 7 to intermediate image 1 |  | 7 | mm | 0.021 | printed | Embodiment 16 (d_7) |
| image_distance_2 | distance from surface 13 to intermediate image 2 |  | 59.0777 | mm | 0.177 | printed | Embodiment 16 (d_13) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/13.28 at the camera and the
  magnification; the camera lens is that of embodiment 5.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
