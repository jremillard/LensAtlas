# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-12
- source: US5632718A
- example: Embodiment 12, in text.md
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
- Numerical aperture at the object 0.00516.
- Half field: 30 degrees.
- Image plane: none, the light leaves the finder for the eye. The last thickness is the paraxial
  focus, a virtual image about 1 m in front.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.49216 / 57.50 |  |
| 2 | 2.4413 | 67.2311 | air | asphere |
| 3 | 39.1495 | 1.5 | 1.49216 / 57.50 |  |
| 4 | infinity | 1.5 | 1.49216 / 57.50 |  |
| 5 | -39.1495 | 78.7484 | air |  |
| 6 | 42.1398 | 3 | 1.49216 / 57.50 |  |
| 7 | -42.1398 | 7 | air |  |
| 8 | infinity | 83.0137 | air | plane of an image |
| 9 | -38.7763 | 1 | 1.76182 / 26.55 |  |
| 10 | 38.7763 | 1 | air |  |
| 11 | 16.8362 | 3 | 1.49216 / 57.50 | asphere |
| 12 | -16.8362 | 92.2068 | air | asphere |
| 13 | infinity | 20.1708 | air | plane of an image |
| 14 | 20.8221 | 3 | 1.49216 / 57.50 |  |
| 15 | -20.8221 | -978.8904 | air |  |

Materials are index / Abbe number.

| surface | K |
|---|---|
| 2 | -0.777 |
| 11 | -1.7877 |
| 12 | -1.7877 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 7 to intermediate image 1 |  | 7 | mm | 0.021 | printed | Embodiment 12 (d_7) |
| image_distance_2 | distance from surface 12 to intermediate image 2 |  | 92.2068 | mm | 0.277 | printed | Embodiment 12 (d_12) |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/20.83 at the camera and the
  magnification; the camera lens is that of embodiment 5.
- The light leaves as if it came from an image about 1 m in front of the eye (about 1 dioptre). The
  patent looks at it with the camera lens of embodiment 5 or with the eye.
- The aspheric surfaces are pure conics: the patent prints P = 1 + K.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
