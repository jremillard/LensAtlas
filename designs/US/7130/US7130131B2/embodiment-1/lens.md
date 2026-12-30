# Zoom lens for a projector, telecentric to the panel, 6 elements, 79 to 111 mm

- lens: US7130131B2/embodiment-1
- source: US7130131B2
- example: Numerical Embodiment 1 in text.md
- type: projection zoom lens
- elements: 6
- surfaces: sphere
- materials: model glass
- configurations: 5
- object: finite
- focal_length_mm: 79 to 111
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon Kabushiki Kaisha from the patent "Zoom optical system". It has 6
elements with spherical surfaces only. The focal length is 79 to 111 mm. The table gives 5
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

| position | focal length | magnification | object distance | d4 | d6 | d12 | d13 |
|---|---|---|---|---|---|---|---|
| 1 | 79 | -2.923 | 48.36519 | 21.86202 | 5.67984 | 35.159 | 230.9954 |
| 2 | 87 | -2.651 | 47.13912 | 15.19551 | 19.84944 | 28.882 | 230.6218 |
| 3 | 95 | -2.425 | 46.18199 | 9.6876 | 32.62555 | 22.5709 | 230.3374 |
| 4 | 103 | -2.235 | 45.51662 | 5.01754 | 44.25388 | 16.278 | 230.125 |
| 5 | 111 | -2.073 | 45.1738 | 1.00717 | 54.88509 | 10 | 229.9732 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -280.591 | 3.4521 | 1.608957 / 60.9254 | element 1 |
| 2 | -54.6077 | 0.1 | air |  |
| 3 | 101.5751 | 3.3972 | 1.551048 / 64.5938 | element 2 |
| 4 | -160.6879 | d4 | air |  |
| 5 | 140.4359 | 3 | 1.663367 / 32.7206 | element 3 |
| 6 | 64.318 | d6 | air |  |
| 7 | -23.3781 | 10 | 1.755201 / 27.5795 | element 4 |
| 8 | 216.9698 | 2.8086 | air |  |
| 9 | -86.6894 | 5.633 | 1.715273 / 47.2944 | element 5 |
| 10 | -36.9573 | 0.1 | air |  |
| 11 | 188.4999 | 10.4429 | 1.665465 / 52.8859 | element 6 |
| 12 | -42.4311 | d12 | air |  |
| 13 | infinity | d13 | air | stop, to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 79 | mm | 0.316 | printed | Numerical Embodiment 1 in text.md |
| f_2 | focal length | position 2 | 87 | mm | 0.348 | printed | Numerical Embodiment 1 in text.md |
| f_3 | focal length | position 3 | 95 | mm | 0.38 | printed | Numerical Embodiment 1 in text.md |
| f_4 | focal length | position 4 | 103 | mm | 0.412 | printed | Numerical Embodiment 1 in text.md |
| f_5 | focal length | position 5 | 111 | mm | 0.444 | printed | Numerical Embodiment 1 in text.md |
| image_1 | paraxial image of the object from the last surface | position 1 | 230 | mm | 2 | printed | Numerical Embodiment 1 in text.md |
| image_2 | paraxial image of the object from the last surface | position 2 | 230 | mm | 2 | printed | Numerical Embodiment 1 in text.md |
| image_3 | paraxial image of the object from the last surface | position 3 | 230 | mm | 2 | printed | Numerical Embodiment 1 in text.md |
| image_4 | paraxial image of the object from the last surface | position 4 | 230 | mm | 2 | printed | Numerical Embodiment 1 in text.md |
| image_5 | paraxial image of the object from the last surface | position 5 | 230 | mm | 2 | printed | Numerical Embodiment 1 in text.md |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Object is the liquid crystal panel, up to 8.89 mm from the axis. The image lies 230 mm behind the
  stop and stays there at all zoom positions, as printed.
- The numerical aperture is that at the image: the stop has a diameter of 40 mm. The magnifications
  are calculated.
- The table was read by an AI from the text of the patent and traced before it was taken.
