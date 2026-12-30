# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-18
- source: US5632718A
- example: Embodiment 18, in text.md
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
- Stop: surface 11.
- Numerical aperture at the object 0.0069.
- Half field: 30 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 2 | 3.5575 | 35.6752 | air |  |
| 3 | 41.1433 | 3 | 1.51633 / 64.15 |  |
| 4 | -41.1433 | 78.3719 | air |  |
| 5 | 41.1433 | 3 | 1.51633 / 64.15 |  |
| 6 | -41.1433 | 39.1529 | air |  |
| 7 | infinity | 41.3193 | air | plane of an image |
| 8 | 147.2366 | 1 | 1.78472 / 25.71 |  |
| 9 | 17.9531 | 3 | 1.51633 / 64.15 |  |
| 10 | -16.3775 | 44.6807 | air |  |
| 11 | infinity | 44.6807 | air |  |
| 12 | 16.3775 | 3 | 1.51633 / 64.15 |  |
| 13 | -17.9531 | 1 | 1.78472 / 25.71 |  |
| 14 | -147.2366 | 41.3193 | air |  |
| 15 | infinity | 14.6359 | air | plane of an image |
| 16 | 15.9009 | 3 | 1.51633 / 64.15 |  |
| 17 | -15.9009 | -992.5522 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 6 to intermediate image 1 |  | 39.1529 | mm | 0.117 | printed | Embodiment 18 (d_6) |
| image_distance_2 | distance from surface 14 to intermediate image 2 |  | 41.3193 | mm | 0.124 | printed | Embodiment 18 (d_14) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/13.87 at the camera and the
  magnification; the camera lens is that of embodiment 5.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
