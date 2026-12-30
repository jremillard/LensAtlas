# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-17
- source: US5632718A
- example: Embodiment 17, in text.md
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
- Stop: surface 5.
- Numerical aperture at the object 0.00865.
- Half field: 30 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 2 | 4.8021 | 3 | air |  |
| 3 | 27.9253 | 93.1871 | 1.51633 / 64.15 |  |
| 4 | -38.3056 | 1 | air |  |
| 5 | infinity | 1 | air |  |
| 6 | 37.4772 | 102.2232 | 1.51633 / 64.15 |  |
| 7 | -18.4422 | 7 | air |  |
| 8 | infinity | 63.4974 | air | plane of an image |
| 9 | 41.4556 | 3 | 1.58913 / 61.18 |  |
| 10 | -11.2437 | 1 | 1.76182 / 26.55 |  |
| 11 | -23.5963 | 64.2923 | air |  |
| 12 | infinity | 20.246 | air | plane of an image |
| 13 | 21.9177 | 3 | 1.51633 / 64.15 |  |
| 14 | -21.9177 | -980.0788 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 7 to intermediate image 1 |  | 7 | mm | 0.021 | printed | Embodiment 17 (d_7) |
| image_distance_2 | distance from surface 11 to intermediate image 2 |  | 64.2923 | mm | 0.193 | printed | Embodiment 17 (d_11) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/14.47 at the camera and the
  magnification; the camera lens is that of embodiment 5.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
