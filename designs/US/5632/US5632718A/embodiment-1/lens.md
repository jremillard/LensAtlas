# Rigid endoscope with a single long objective and an eyepiece, field 60.2 degrees

- lens: US5632718A/embodiment-1
- source: US5632718A
- example: Embodiment 1, in text.md
- type: endoscope
- elements: 12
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
- Numerical aperture at the object 0.0032.
- Half field: 30.1 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 2 | 5.141 | 167.5 | air |  |
| 3 | 87.861 | 2 | 1.51633 / 64.15 |  |
| 4 | infinity | 2 | 1.51633 / 64.15 |  |
| 5 | -87.861 | 167.63 | air |  |
| 6 | infinity | 30 | air | plane of an image |
| 7 | 24.6552 | 3 | 1.69680 / 55.52 |  |
| 8 | -17.2217 | 1 | 1.69895 / 30.12 |  |
| 9 | -560.9511 | 40.4125 | air |  |
| 10 | 8.8507 | 3 | 1.51633 / 64.15 |  |
| 11 | -5.2344 | 1 | 1.71736 / 29.51 |  |
| 12 | 59.7461 | 1 | air |  |
| 13 | 8.8507 | 3 | 1.51633 / 64.15 |  |
| 14 | -5.2344 | 1 | 1.71736 / 29.51 |  |
| 15 | 59.7461 | 15.5875 | air |  |
| 16 | 23.5293 | 3 | 1.51633 / 64.15 |  |
| 17 | -24.0097 | 8 | air |  |
| 18 | infinity | 16.2546 | air | plane of an image |
| 19 | 21.218 | 0.9 | 1.78472 / 25.71 |  |
| 20 | 8.175 | 2.6 | 1.66672 / 48.32 |  |
| 21 | -18.796 | -998.8049 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 5 to intermediate image 1 |  | 167.63 | mm | 0.503 | printed | Embodiment 1 (d_5) |
| image_distance_2 | distance from surface 17 to intermediate image 2 |  | 8 | mm | 0.024 | printed | Embodiment 1 (d_17) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The text prints r_3 = 87.1610. US5902232A, a later patent with the same tables, prints 87.8610,
  the mirror image of r_5, and only this puts the first image at the printed place.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
