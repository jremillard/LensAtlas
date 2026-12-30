# Long objective of a rigid endoscope, one aspheric surface, field 70 degrees

- lens: US5632718A/embodiment-3
- source: US5632718A
- example: Embodiment 3, in text.md
- type: endoscope objective
- elements: 3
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
- Numerical aperture at the object 0.002.
- Half field: 35 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.49216 / 57.50 |  |
| 2 | 1.6894 | 167.5 | air |  |
| 3 | 83.1893 | 2 | 1.49216 / 57.50 |  |
| 4 | infinity | 2 | 1.49216 / 57.50 |  |
| 5 | -83.1893 | 167.5 | air |  |
| 6 | infinity | 0 | air | plane of an image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 5 to intermediate image 1 |  | 167.5 | mm | 0.503 | printed | Embodiment 3 (d_5) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
