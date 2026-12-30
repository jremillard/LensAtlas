# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-13
- source: US5632718A
- example: Embodiment 13, in text.md
- type: endoscope
- elements: 7
- surfaces: sphere, conic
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
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 30 from surface 1.
- Stop: surface 4.
- Numerical aperture at the object 0.00455.
- Half field: 30 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.49216 / 57.50 |  |
| 2 | 2.4989 | 57.0401 | air | asphere |
| 3 | 33.5464 | 1.5 | 1.49216 / 57.50 |  |
| 4 | infinity | 1.5 | 1.49216 / 57.50 |  |
| 5 | -33.5464 | 65.5966 | air |  |
| 6 | 39.9491 | 3 | 1.49216 / 57.50 |  |
| 7 | -39.9491 | 7 | air |  |
| 8 | infinity | 93.8257 | air | plane of an image |
| 9 | -28.0116 | 1 | 1.58423 / 30.30 |  |
| 10 | 28.0116 | 1 | air |  |
| 11 | 16.9806 | 3 | 1.49216 / 57.50 | asphere |
| 12 | -16.9806 | 104.7376 | air | asphere |
| 13 | infinity | 20.1462 | air | plane of an image |
| 14 | 20.7965 | 3 | 1.49216 / 57.50 |  |
| 15 | -20.7965 | -986.7822 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.7592 |
| 11 | -1.5399 |
| 12 | -1.5399 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 7 to intermediate image 1 |  | 7 | mm | 0.021 | printed | Embodiment 13 (d_7) |
| image_distance_2 | distance from surface 12 to intermediate image 2 |  | 104.7376 | mm | 0.314 | printed | Embodiment 13 (d_12) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/23.67 at the camera and the
  magnification; the camera lens is that of embodiment 5.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The aspheric surfaces are pure conics: the patent prints P = 1 + K.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
