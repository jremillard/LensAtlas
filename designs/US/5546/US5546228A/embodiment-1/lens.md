# Relay lens for an electronic camera behind a photographic lens, 6 elements, magnification 0.6

- lens: US5546228A/embodiment-1
- source: US5546228A
- example: Embodiment 1 in text.md
- type: relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -105
- magnification: -0.6
- wavelength_um: 0.5876
- reading: AI

## Description

A relay lens by Nikon from the patent "Re-imaging optical system". It makes a smaller picture of the
image of an ordinary camera lens on an electronic sensor, and the light arrives there almost
straight (telecentric). It has 6 elements in two groups.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at a distance of -14 from surface 1.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Aperture: numerical aperture 0.04.
- Field: image heights up to 5.5.
- Image plane: the last thickness is the calculated paraxial image. The printed distance is an
  expected result.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 25.2 | 4 | 1.78797 / 47.5 | element 1 |
| 2 | infinity | 20 | air |  |
| 3 | -281 | 2 | 1.7552 / 27.6 | element 2 |
| 4 | 8.7 | 7 | air |  |
| 5 | 75.3 | 5 | 1.7481 / 52.3 | element 3 |
| 6 | -13.4 | 43.5 | air |  |
| 7 | 442.3 | 2 | 1.7847 / 26.1 | element 4 |
| 8 | 14.7 | 9 | 1.51454 / 61.1 | element 5 |
| 9 | -59.1 | 0.5 | air |  |
| 10 | 26.7 | 5.5 | 1.6968 / 55.6 | element 6 |
| 11 | -61.7 | 30.6675 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -105 | mm | 2.5 | printed | Embodiment 1 in text.md |
| image_distance | distance from the last surface to the image |  | 30.8 | mm | 0.2 | printed | Table 1 in text.md |
| magnification | magnification |  | -0.6 |  | 0.006 | printed | Table 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first image lies 14 mm behind surface 1: the light of the camera lens runs towards it. It is a
  virtual object, and its distance is negative.
- Radii and spaces have one decimal only, so the focal length is up to 2 % off.
- The table was read by an AI from the text of the patent and traced before it was taken.
