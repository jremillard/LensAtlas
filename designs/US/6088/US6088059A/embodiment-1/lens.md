# Camera lens with a diffractive surface, 10 elements, 45 mm, f/2.8

- lens: US6088059A/embodiment-1
- source: US6088059A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 9
- surfaces: sphere, diffractive
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 45
- f_number: 2.8
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Electronic imaging apparatus having
image quality-improving means". It has 9 elements with spherical surfaces only. The focal length is
45 mm at f/2.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Diffractive surface: it adds the optical path φ(r) = C2 r² in mm at the design wavelength of 587.6
  nm, first order. A negative C2 focuses.

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Field: image heights up to 10.6.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.568 | 9.5712 | 1.80401 / 42.24 | element 1 |
| 2 | -2114.4267 | 0.15 | air |  |
| 3 | 113.6029 | 6.7066 | 1.6231 / 49.55 | element 2 |
| 4 | 203.4951 | 1.8 | air |  |
| 5 | -226.5043 | 15.97 | 1.48915 / 70.21 | element 3 |
| 6 | 16.2637 | 3.4441 | air |  |
| 7 | 190.2508 | 14.746 | 1.69675 / 50.81 | element 4 |
| 8 | 64.3775 | 3 | air |  |
| 9 | infinity | 15.5316 | air | stop |
| 10 | 263.4421 | 10.208 | 1.80401 / 42.24 | element 5 |
| 11 | 48.6675 | 1.6126 | air |  |
| 12 | 163.5026 | 5.3722 | 1.48915 / 70.21 | element 6 |
| 13 | -38.5981 | 0.15 | air |  |
| 14 | 17730 | 7.4969 | 1.51977 / 52.42 | element 7 |
| 15 | -23.4478 | 2.1285 | air |  |
| 16 | -22.4235 | 4.6763 | 1.80642 / 34.97 | element 8 |
| 17 | -43.2785 | 0.15 | air |  |
| 18 | 359.0173 | 7.1648 | 1.48915 / 70.21 | element 9 |
| 19 | -32.15 | 1 | air |  |
| 20 | infinity | 3.5 | 1.46008 / 66.75 | plate |
| 21 | infinity | 0.1 | air | diffractive |
| 22 | infinity | 2 | 1.51825 / 64.15 | plate |
| 23 | infinity | 22 | 1.51825 / 64.15 | plate |
| 24 | infinity | 10 | 1.51825 / 64.15 | plate |
| 25 | infinity | 55 | 1.58566 / 46.39 | plate |
| 26 | infinity | 7.3 | air | to the image |

Materials are index / Abbe number.

Diffractive terms, in mm of light path at 0.5876 µm:

| surface | C2 |
|---|---|
| 21 | -0.000110595 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 45 | mm | 0.18 | printed | Example 1 in text.md |
| bf | paraxial focus from the last surface |  | 7.3 | mm | 0.27 | printed | Example 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent describes the diffractive surface as a layer with the index 930 and the Abbe number
  -3.45 between a plane and a radius of -4.2 x 10^6. Here it is the optical path of this layer at
  surface 21. The printed ratio of the focal lengths, 0.00996, follows.
- Misprint corrected: the Abbe number of the third lens is 70.21, the patent text has 49.55, the
  number of the lens in front of it. The other lenses with the index 1.48915 have 70.21.
- Surfaces 22 to 26 are filters and the prism of the camera.
- The table was read by an AI from the text of the patent and traced before it was taken.
