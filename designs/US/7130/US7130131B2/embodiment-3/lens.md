# Zoom lens for a projector, telecentric to the panel, 6 elements, 76 to 111 mm

- lens: US7130131B2/embodiment-3
- source: US7130131B2
- example: Numerical Embodiment 3 in text.md
- type: projection zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 76 to 111
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon Kabushiki Kaisha from the patent "Zoom optical system". It has 6
elements with spherical surfaces only. The focal length is 76 to 111 mm. The table gives 5
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 13.
- Aperture: 40 mm diameter at the stop.
- Field: object heights up to 8.89.
- Image plane: the last thickness is the paraxial image of the object. The patent prints 230 mm.

| position | focal length | magnification | object distance | d4 | d6 | d10 | d12 | d13 |
|---|---|---|---|---|---|---|---|---|
| 1 | 76 | -3.047 | 49.5327 | 17.72562 | 5.2085 | 0.1 | 37.2096 | 231.6704 |
| 2 | 84.8 | -2.726 | 48.03719 | 13.38555 | 18.25409 | 0.29718 | 29.8024 | 231.0945 |
| 3 | 93.5 | -2.468 | 46.75845 | 9.48172 | 30.17917 | 0.41755 | 22.9395 | 230.752 |
| 4 | 102.3 | -2.258 | 45.74699 | 6.05585 | 41.00009 | 0.49469 | 16.3677 | 230.6389 |
| 5 | 111 | -2.077 | 45 | 3.0532 | 51.1668 | 0.5564 | 10 | 230.4158 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2192.98402 | 4.332397104 | 1.588497 / 62.092 | element 1 |
| 2 | -57.43703613 | 0.1 | air |  |
| 3 | 81.95768716 | 4.395227763 | 1.529493 / 66.3028 | element 2 |
| 4 | -217.3088058 | d4 | air |  |
| 5 | -550.948903 | 3.189600097 | 1.629112 / 41.6196 | element 3 |
| 6 | 96.3860549 | d6 | air |  |
| 7 | -24.02987916 | 10 | 1.755201 / 27.5795 | element 4 |
| 8 | 232.3916239 | 2.498801769 | air |  |
| 9 | -94.69522482 | 5.707569444 | 1.633003 / 57.9297 | element 5 |
| 10 | -35.72071091 | d10 | air |  |
| 11 | 189.2260616 | 10 | 1.698835 / 48.9198 | element 6 |
| 12 | -45.01754526 | d12 | air |  |
| 13 | infinity | d13 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 76 | mm | 0.304 | printed | Numerical Embodiment 3 in text.md |
| f_2 | focal length | position 2 | 84.8 | mm | 0.339 | printed | Numerical Embodiment 3 in text.md |
| f_3 | focal length | position 3 | 93.5 | mm | 0.374 | printed | Numerical Embodiment 3 in text.md |
| f_4 | focal length | position 4 | 102.3 | mm | 0.409 | printed | Numerical Embodiment 3 in text.md |
| f_5 | focal length | position 5 | 111 | mm | 0.444 | printed | Numerical Embodiment 3 in text.md |
| image_1 | paraxial image of the object from the last surface | position 1 | 230 | mm | 2 | printed | Numerical Embodiment 3 in text.md |
| image_2 | paraxial image of the object from the last surface | position 2 | 230 | mm | 2 | printed | Numerical Embodiment 3 in text.md |
| image_3 | paraxial image of the object from the last surface | position 3 | 230 | mm | 2 | printed | Numerical Embodiment 3 in text.md |
| image_4 | paraxial image of the object from the last surface | position 4 | 230 | mm | 2 | printed | Numerical Embodiment 3 in text.md |
| image_5 | paraxial image of the object from the last surface | position 5 | 230 | mm | 2 | printed | Numerical Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object is the liquid crystal panel, up to 8.89 mm from the axis. The image lies 230 mm behind the
  stop and stays there at all zoom positions, as printed.
- The numerical aperture is that at the image: the stop has a diameter of 40 mm. The magnifications
  are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
