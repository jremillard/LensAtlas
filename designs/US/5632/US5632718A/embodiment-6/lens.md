# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-6
- source: US5632718A
- example: Embodiment 6, in text.md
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
- Numerical aperture at the object 0.00575.
- Half field: 30 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 2 | 5.1763 | 68.4331 | air |  |
| 3 | 40.1441 | 1.5 | 1.51633 / 64.15 |  |
| 4 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 5 | -40.1441 | 71.372 | air |  |
| 6 | 43.6088 | 3 | 1.51633 / 64.15 |  |
| 7 | -43.6088 | 7 | air |  |
| 8 | infinity | 91.7825 | air | plane of an image |
| 9 | 29.9977 | 1 | 1.76182 / 26.55 |  |
| 10 | 14.1459 | 3 | 1.58913 / 61.18 |  |
| 11 | -68.4094 | 90.6124 | air |  |
| 12 | infinity | 20.153 | air | plane of an image |
| 13 | 21.8162 | 3 | 1.51633 / 64.15 |  |
| 14 | -21.8162 | -982.577 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 7 to intermediate image 1 |  | 7 | mm | 0.021 | printed | Embodiment 6 (d_7) |
| image_distance_2 | distance from surface 11 to intermediate image 2 |  | 90.6124 | mm | 0.272 | printed | Embodiment 6 (d_11) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/20.71 at the camera and the
  magnification; the camera lens is that of embodiment 5.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
