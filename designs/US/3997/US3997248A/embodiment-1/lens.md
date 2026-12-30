# Camera lens, 6 elements, 100 mm, f/2

- lens: US3997248A/embodiment-1
- source: US3997248A
- example: Embodiment 1 in text.md
- type: camera lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 100
- f_number: 2
- wavelength_um: 0.5876
- reading: AI

## Description

A camera lens by Olympus Optical Co., Ltd. from the patent "Large aperture telephoto lens system".
It has 6 elements with spherical surfaces only. The focal length is 100 mm at f/2.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: 10 behind surface 8, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 41.623 | 7 | 1.62041 / 60.27 | element 1 |
| 2 | 119.125 | 0.16 | air |  |
| 3 | 36.34 | 5.5 | 1.6223 / 53.2 | element 2 |
| 4 | 68.521 | 0.16 | air |  |
| 5 | 30.05 | 5 | 1.62041 / 60.27 | element 3 |
| 6 | 49.039 | 3.78 | air |  |
| 7 | 70.094 | 2.2 | 1.78472 / 25.71 | element 4 |
| 8 | 18.224 | 20 | air |  |
| 9 | -44.4 | 9.49 | 1.64769 / 33.8 | element 5 |
| 10 | -74.931 | 0.2 | air |  |
| 11 | 100.258 | 3.51 | 1.7552 / 27.51 | element 6 |
| 12 | -216.912 | 39.98663 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 100 | mm | 0.4 | printed | Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The patent prints 41.823 for the radius of surface 1. It is 41.623: with it the focal length is
  99.99 (100.70 as printed) and the first four lenses have the printed focal length 123.31
  (calculated 123.33) and the printed image distance 72.89 (calculated 72.90).
- The table was read by an AI from the text of the patent and traced before it was taken.
