# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-23
- source: US5632718A
- example: Embodiment 23, in text.md
- type: endoscope
- elements: 16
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
- Numerical aperture at the object 0.00926.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 2 | 3.5063 | 34.6896 | air |  |
| 3 | 22.3925 | 1.5 | 1.51633 / 64.15 |  |
| 4 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 5 | -22.3258 | 40.0104 | air |  |
| 6 | 42.0295 | 3 | 1.51633 / 64.15 |  |
| 7 | -42.2079 | 6 | air |  |
| 8 | infinity | 1.6886 | air | plane of an image |
| 9 | 17.0754 | 39.131 | 1.62004 / 36.26 |  |
| 10 | infinity | 0.2955 | air |  |
| 11 | 20.9646 | 1 | 1.80610 / 40.95 |  |
| 12 | 5.7017 | 3 | 1.65160 / 58.52 |  |
| 13 | -10.5362 | 1.5653 | air |  |
| 14 | infinity | 39.131 | 1.62004 / 36.26 |  |
| 15 | -17.0754 | 1.6886 | air |  |
| 16 | infinity | 1.6886 | air | plane of an image |
| 17 | 17.0754 | 39.131 | 1.62004 / 36.26 |  |
| 18 | infinity | 0.2955 | air |  |
| 19 | 20.9646 | 1 | 1.80610 / 40.95 |  |
| 20 | 5.7017 | 3 | 1.65160 / 58.52 |  |
| 21 | -10.5362 | 1.5653 | air |  |
| 22 | infinity | 39.131 | 1.62004 / 36.26 |  |
| 23 | -17.0754 | 1.6886 | air |  |
| 24 | infinity | 1.6886 | air | plane of an image |
| 25 | 17.0754 | 39.131 | 1.62004 / 36.26 |  |
| 26 | infinity | 0.2955 | air |  |
| 27 | 20.9646 | 1 | 1.80610 / 40.95 |  |
| 28 | 5.7017 | 3 | 1.65160 / 58.52 |  |
| 29 | -10.5362 | 1.5653 | air |  |
| 30 | infinity | 39.131 | 1.62004 / 36.26 |  |
| 31 | -17.0754 | 1.6886 | air |  |
| 32 | infinity | 0 | air | plane of an image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 7 to intermediate image 1 |  | 6 | mm | 0.02 | printed | Embodiment 23 (d_7) |
| image_distance_2 | distance from surface 15 to intermediate image 2 |  | 1.6886 | mm | 0.02 | printed | Embodiment 23 (d_15) |
| image_distance_3 | distance from surface 23 to intermediate image 3 |  | 1.6886 | mm | 0.02 | printed | Embodiment 23 (d_23) |
| image_distance_4 | distance from surface 31 to intermediate image 4 |  | 1.6886 | mm | 0.02 | printed | Embodiment 23 (d_31) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/7.16 and the magnification.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
