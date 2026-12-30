# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-10
- source: US5632718A
- example: Embodiment 10, in text.md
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
- Stop: surface 4.
- Numerical aperture at the object 0.0064.
- Half field: 30 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 2 | 5.1065 | 85.2715 | air |  |
| 3 | 45.9553 | 1.5 | 1.51633 / 64.15 |  |
| 4 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 5 | -45.9553 | 83.382 | air |  |
| 6 | 41.9389 | 6 | 1.51633 / 64.15 |  |
| 7 | infinity | 6 | 1.51633 / 64.15 |  |
| 8 | -41.9389 | 75.0594 | air |  |
| 9 | 57.874 | 3 | 1.58913 / 61.18 |  |
| 10 | -10.9911 | 1 | 1.76182 / 26.55 |  |
| 11 | -24.5483 | 76.4871 | air |  |
| 12 | infinity | 20.1964 | air | plane of an image |
| 13 | 21.8634 | 3 | 1.51633 / 64.15 |  |
| 14 | -21.8634 | -982.4129 | air |  |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 11 to intermediate image 1 |  | 76.4871 | mm | 0.229 | printed | Embodiment 10 (d_11) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- US5902232A, a later patent with the same tables, prints r_11 = -25.5483. The value here, -24.5483,
  puts the image at the printed place.
- The numerical aperture at the object follows from the printed F/18.72 at the camera and the
  magnification; the camera lens is that of embodiment 5.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
