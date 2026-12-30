# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-8
- source: US5632718A
- example: Embodiment 8, in text.md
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
- Stop: surface 4.
- Numerical aperture at the object 0.00659.
- Half field: 30 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 2 | 5.1142 | 82.0469 | air |  |
| 3 | 47.8629 | 3 | 1.58913 / 61.18 |  |
| 4 | -13.2592 | 1 | 1.76182 / 26.55 |  |
| 5 | -34.2575 | 87.7317 | air |  |
| 6 | 45.1573 | 3 | 1.51633 / 64.15 |  |
| 7 | -45.1573 | 7 | air |  |
| 8 | infinity | 76.2107 | air | plane of an image |
| 9 | 39.3499 | 3 | 1.51633 / 64.15 |  |
| 10 | -39.3499 | 76.2107 | air |  |
| 11 | infinity | 20.1992 | air | plane of an image |
| 12 | 21.8665 | 3 | 1.51633 / 64.15 |  |
| 13 | -21.8665 | -980.5355 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 7 to intermediate image 1 |  | 7 | mm | 0.021 | printed | Embodiment 8 (d_7) |
| image_distance_2 | distance from surface 10 to intermediate image 2 |  | 76.2107 | mm | 0.229 | printed | Embodiment 8 (d_10) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/18.17 at the camera and the
  magnification; the camera lens is that of embodiment 5.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
