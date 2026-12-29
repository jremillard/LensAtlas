# Relay lens, 6 elements

- lens: US4204748A/example-2
- source: US4204748A
- example: Example 2
- type: microscope relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- magnification: 1
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Olympus Optical Co., Ltd. from the patent "Focal relay lens system for an inverted
microscope". It has 6 elements with spherical surfaces only. Object and image are both at finite
distances.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- The surfaces are in the order of the patent.

## System

- Object at a distance of 97.726 from surface 1.
- Stop: not given. Use surface 1. No expected value depends on it.
- Aperture: not given. No expected value depends on it. Use an entrance pupil of 4.89 mm for drawings.
- Field: not given.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 86.711 | 2.689 | 1.68893 / 31.08 | element 1 |
| 2 | 39.276 | 5.762 | 1.48749 / 70.15 | element 2 |
| 3 | -66.872 | 213.43 | air |  |
| 4 | 48.194 | 4.556 | 1.51633 / 64.15 | element 3 |
| 5 | -32.508 | 2.42 | 1.64769 / 33.8 | element 4 |
| 6 | -296.368 | 0.668 | air |  |
| 7 | 24.488 | 5.232 | 1.6223 / 53.2 | element 5 |
| 8 | -68.46 | 2.896 | 1.53996 / 59.57 | element 6 |
| 9 | 17.498 | 77.136 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| m | magnification, absolute value, object at the given distance |  | 1 |  | 0.005 | printed | text next to the table |
| image | distance from the last surface of the table to the paraxial image |  | 77.136 | mm | 0.309 | printed | last distance of the table |
| fg1 | focal length of the lens group of surfaces 1 to 3 |  | 100 | mm | 0.8 | printed | text or table |
| fg2 | focal length of the lens group of surfaces 4 to 9 |  | 100 | mm | 0.8 | printed | text or table |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent office, because the program could not read
  it. The printed values were calculated from it with a separate paraxial program. A second AI then
  compared this file with the patent.
- Field: the plots of the patent are labelled with a field number of 30, the diameter of the image
  that this lens relays. That image is 82.206 behind the plane used as the object here, so the
  number does not hold for this object.
- Aperture: the plots of the patent are labelled with a numerical aperture of 0.032. It belongs to
  the same image, not to the object used here.
