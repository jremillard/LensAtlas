# Slender rigid endoscope with few lenses, objective and relays, field 60 degrees

- lens: US5632718A/embodiment-5
- source: US5632718A
- example: Embodiment 5, in text.md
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
- Stop: surface 4.
- Numerical aperture at the object 0.00657.
- Half field: 30 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.8 | 1.80610 / 40.95 |  |
| 2 | 5.1239 | 80.2734 | air |  |
| 3 | 46.7013 | 1.5 | 1.51633 / 64.15 |  |
| 4 | infinity | 1.5 | 1.51633 / 64.15 |  |
| 5 | -46.7013 | 85.1824 | air |  |
| 6 | 45.0033 | 3 | 1.51633 / 64.15 |  |
| 7 | -45.0033 | 7 | air |  |
| 8 | infinity | 77.6197 | air | plane of an image |
| 9 | 68.6864 | 3 | 1.58913 / 61.18 |  |
| 10 | -11.2095 | 1 | 1.76182 / 26.55 |  |
| 11 | -23.7341 | 79.1246 | air |  |
| 12 | infinity | 20.1878 | air | plane of an image |
| 13 | 21.8541 | 3 | 1.51633 / 64.15 |  |
| 14 | -21.8541 | 19.202 | air |  |
| 15 | infinity | 1 | 1.51633 / 64.15 |  |
| 16 | infinity | 3.1818 | air |  |
| 17 | 13.71 | 1.37 | 1.72000 / 50.25 |  |
| 18 | -13.71 | 1 | 1.78472 / 25.71 |  |
| 19 | infinity | 6.6282 | air |  |
| 20 | -6.812 | 1.5 | 1.84666 / 23.78 |  |
| 21 | -3.705 | 0.8 | 1.62374 / 47.10 |  |
| 22 | 8.719 | 4.526 | air |  |
| 23 | 18.929 | 2.76 | 1.62041 / 60.06 |  |
| 24 | -13.442 | 0.2 | air |  |
| 25 | 9.197 | 4.71 | 1.51633 / 64.15 |  |
| 26 | -9.197 | 0.8 | 1.85026 / 32.28 |  |
| 27 | 23.081 | 3.596 | air |  |
| 28 | infinity | 1 | 1.51633 / 64.15 |  |
| 29 | infinity | 14.1 | air |  |
| 30 | infinity | 0 | air | plane of an image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| image_distance_1 | distance from surface 7 to intermediate image 1 |  | 7 | mm | 0.021 | printed | Embodiment 5 (d_7) |
| image_distance_2 | distance from surface 11 to intermediate image 2 |  | 79.1246 | mm | 0.237 | printed | Embodiment 5 (d_11) |
| image_distance_3 | distance from surface 29 to intermediate image 3 |  | 14.1 | mm | 0.042 | printed | Embodiment 5 (d_29) |
| f | focal length |  | 8.13 | mm | 0.03 | printed | Embodiment 5 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The numerical aperture at the object follows from the printed F/17.83 at the camera and the
  magnification.
- The distance from the object is printed as 30 mm. The planes of the images inside the tube are
  printed as surfaces, and the traced images fall on them within a few hundredths of a millimetre.
- The table was read by an AI from the text of the patent and traced before it was taken.
