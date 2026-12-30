# Rigid endoscope with a single long objective and a camera lens, field 61.3 degrees

- lens: US5632718A/embodiment-2
- source: US5632718A
- example: Embodiment 2, in text.md
- type: endoscope
- elements: 9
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
- Numerical aperture at the object 0.0033.
- Half field: 30.65 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 2 | 5.141 | 167.5 | air |  |
| 3 | 87.861 | 2 | 1.51633 / 64.15 |  |
| 4 | infinity | 2 | 1.51633 / 64.15 |  |
| 5 | -87.861 | 167.63 | air |  |
| 6 | infinity | 30 | air | plane of an image |
| 7 | 25.304 | 3 | 1.69680 / 55.52 |  |
| 8 | -15.504 | 1 | 1.69895 / 30.12 |  |
| 9 | infinity | 45.28 | air |  |
| 10 | 9.034 | 3 | 1.51633 / 64.15 |  |
| 11 | -5.971 | 1 | 1.71736 / 29.51 |  |
| 12 | 49.023 | 1 | air |  |
| 13 | 9.034 | 3 | 1.51633 / 64.15 |  |
| 14 | -5.971 | 1 | 1.71736 / 29.51 |  |
| 15 | 49.023 | 31.84103 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 5 to intermediate image 1 |  | 167.63 | mm | 0.503 | printed | Embodiment 2 (d_5) |
| image_height | image height | half field 30.65 degrees | 3.27 | mm | 0.02 | printed | Embodiment 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
