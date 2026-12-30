# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-24
- source: US5632718A
- example: Embodiment 24, in text.md
- type: endoscope
- elements: 6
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
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Numerical aperture at the object 0.00732.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 2 | 5.11 | 75.77 | air |  |
| 3 | 45.37 | 1.5 | 1.51633 / 64.15 |  |
| 4 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 5 | -45.37 | 86.42 | air |  |
| 6 | 44.106 | 3 | 1.51633 / 64.15 |  |
| 7 | -44.106 | 6 | air |  |
| 8 | infinity | 85.63 | air | plane of an image |
| 9 | 30.722 | 3 | 1.51633 / 64.15 |  |
| 10 | -14.737 | 1 | 1.78472 / 25.71 |  |
| 11 | -31.791 | 85.36 | air |  |
| 12 | infinity | 0 | air | plane of an image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 7 to intermediate image 1 |  | 6 | mm | 0.02 | printed | Embodiment 24 (d_7) |
| image_distance_2 | distance from surface 11 to intermediate image 2 |  | 85.36 | mm | 0.256 | printed | Embodiment 24 (d_11) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/11.62 and the magnification.
- The distance from the object is printed as 30 mm. The planes of the images are printed as
  surfaces; the traced images fall 0.14 and 0.09 beside them, as the radii have only few digits.
- The table was read by an AI from the text of the patent and traced before it was taken.
