# Relay lens for an electronic camera behind a photographic lens, 6 elements, magnification 0.6

- lens: US5546228A/embodiment-4
- source: US5546228A
- example: Embodiment 4 in text.md
- type: relay lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: -235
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
- Aperture: numerical aperture 0.03.
- Field: image heights up to 5.5.
- Image plane: the last thickness is the calculated paraxial image. The printed distance is an
  expected result.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.7 | 4 | 1.78797 / 47.5 | element 1 |
| 2 | infinity | 26 | air |  |
| 3 | -33.5 | 2 | 1.74 / 28.2 | element 2 |
| 4 | 9 | 7 | air |  |
| 5 | 67 | 5 | 1.7481 / 52.3 | element 3 |
| 6 | -14.1 | 51.8 | air |  |
| 7 | -138.6 | 2 | 1.75692 / 31.6 | element 4 |
| 8 | 16.8 | 8 | 1.62041 / 60.1 | element 5 |
| 9 | -45 | 0.5 | air |  |
| 10 | 26.1 | 5 | 1.713 / 53.9 | element 6 |
| 11 | 129.71 | 39.49198 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | -235 | mm | 2.5 | printed | Embodiment 4 in text.md |
| image_distance | distance from the last surface to the image |  | 39.4 | mm | 0.2 | printed | Table 4 in text.md |
| magnification | magnification |  | -0.6 |  | 0.006 | printed | Table 4 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The first image lies 14 mm behind surface 1: the light of the camera lens runs towards it. It is a
  virtual object, and its distance is negative.
- Radii and spaces have one decimal only, so the focal length is up to 2 % off.
- The space to the image is given in air. A prism that splits the colors stands in it in the camera.
- The table was read by an AI from the text of the patent and traced before it was taken.
